#!/usr/bin/env python3
"""Generates the nanite and raw production modules of VS_PlayerShipyard.

For every production module of the installed game (base game and ego_dlc_*
extensions, recyclers excluded) this script writes

  * Mk2/Mk3/Mk4 nanite copies (cycle time / 2, / 4, / 8) and, where the module's
    recipe has an input that is not a raw resource, a Raw copy that produces
    straight from raw resources;
  * the production methods and product recipes those copies run;
  * a raw-resource build recipe (build method "player") for the game's own
    production modules and for every generated module.

Nothing of the game is stored in this script: recipes, prices, macro files and
text references are read from the game folder given with --game. That folder
must hold the unpacked game files (libraries/wares.xml, assets/..., and the
same below extensions/ego_dlc_*).

Usage:
    python gen_production_modules.py --game <unpacked game folder>
    python gen_production_modules.py --game <unpacked game folder> --check

The output goes into marked regions of the mod's existing files

    <!--GENERATED:009:<name> BEGIN (tools\\gen_production_modules.py, do not edit)-->
    <!--GENERATED:009:<name> END-->

and into assets/structures/production/macros/. Only the lines between a marker
pair are replaced. --check writes nothing and exits with 1 when a file differs
from what would be generated. Standard library only (plus genlib.py next to
this script); the result depends on nothing but the game files and the files
of the mod.

Files named prod_pla_<...>_nanite<N>_macro.xml or prod_pla_<...>_raw_macro.xml
in assets/structures/production/macros/ belong to this script: a run without
--check deletes, without asking, every file of that shape it did not write.

Needs Python 3.12 or newer. The XML it reads is the runner's own game files
and the files of the mod; do not point --game at files from another source.
"""

import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

# genlib.py lies next to this script; python -I leaves that folder off the path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from genlib import (RAW_WARES, Game, GenError, RawVectors, apply_regions, att, attributes,
                        edit_once, hu, need, number, primary_lines, primary_of, run)
except ImportError as error:
    print("ERROR: cannot load genlib.py, which must lie next to this script: %s" % error,
          file=sys.stderr)
    sys.exit(2)

# --- Switches -----------------------------------------------------------------

# Tags of the generated production methods and product productions. An empty
# string leaves the attribute out.
PRODUCTION_TAGS = "noplayerbuild"

# --- Constants of the mod -----------------------------------------------------

EXTENSION = "PlayerShipyard"
PAGE = 414162
RACES = ("paranid", "teladi", "split", "boron", "terran")

# key: (speed N, cost factor, research ware, description id, tier name reference, label)
NANITE = {
    "nanite2": (2, Fraction(11, 5), "research_pla_nanite_01", 1302, "{20111,201}", "Mk2"),
    "nanite4": (4, Fraction(22, 5), "research_pla_nanite_02", 1304, "{20111,301}", "Mk3"),
    "nanite8": (8, Fraction(44, 5), "research_pla_nanite_03", 1308, "{20111,401}", "Mk4"),
}
RAW_KEY = "raw"
RAW_FACTOR = Fraction(11, 5)
RAW_RESEARCH = "research_pla_nanite_01"
RAW_DESCRIPTION = 1310
RAW_SUFFIX = "{%d,1003}" % PAGE
RAW_LABEL = "Raw"
VARIANTS = ("nanite2", "nanite4", "nanite8", RAW_KEY)

BASE_RESEARCH = "research_module_production"
BUILD_METHOD = "player"
BUILD_METHOD_NAME = "{414157,101}"

# Module wares that already carry a hand-written raw build recipe in this mod.
BUILD_RECIPE_SKIP = (
    "module_gen_prod_energycells_01",
    "module_ter_prod_computronicsubstrate_01",
    "module_ter_prod_metallicmicrolattice_01",
    "module_ter_prod_siliconcarbide_01",
)

# Expected shape of the game data (X4 9.00 with the Boron, Split, Terran and
# Pirate extensions). The script stops when the game differs.
EXPECTED_MODULES = 60
EXPECTED_RACE_MODULES = {
    "prod_bor_medicalsupplies_macro": "boron",
    "prod_par_medicalsupplies_macro": "paranid",
    "prod_spl_medicalsupplies_macro": "split",
    "prod_tel_advancedcomposites_macro": "teladi",
    "prod_tel_engineparts_macro": "teladi",
    "prod_tel_hullparts_macro": "teladi",
    "prod_tel_medicalsupplies_macro": "teladi",
    "prod_tel_scanningarrays_macro": "teladi",
    "prod_ter_energycells_macro": "terran",
    "prod_ter_medicalsupplies_macro": "terran",
}

MACRO_FOLDER = ("assets", "structures", "production", "macros")
MACRO_FOLDER_WIN = "\\".join(MACRO_FOLDER)
# File names of the macros this script owns (also the names of task 006).
OWN_MACRO_NAME = re.compile(r"prod_pla_.+_(nanite\d+|raw)_macro\.xml")

TASK = "009"
SCRIPT = "gen_production_modules.py"


# --- Arithmetic ---------------------------------------------------------------

def decimal_text(value):
    """Exact decimal notation of a rational, without trailing zeros."""
    value = Fraction(value)
    need(value >= 0, "negative time %s" % value)
    scale = 0
    while (value.numerator * 10 ** scale) % value.denominator:
        scale += 1
        need(scale <= 12, "%s has no finite decimal notation" % value)
    digits = str(value.numerator * 10 ** scale // value.denominator).rjust(scale + 1, "0")
    return digits if scale == 0 else digits[:-scale] + "." + digits[-scale:]


# --- Reading the game ---------------------------------------------------------

class ModuleGame(Game):
    """The game's wares and methods plus its production module macros."""

    def __init__(self, folder):
        super().__init__(folder)
        self.macros = {}
        for source, root_folder in [("", folder)] + [(d.name, d) for d in self.dlcs]:
            macro_folder = root_folder.joinpath(*MACRO_FOLDER)
            if not macro_folder.is_dir():
                continue
            for path in sorted(macro_folder.glob("*.xml"), key=lambda p: p.name):
                data = path.read_bytes()
                try:
                    root = ET.fromstring(data)
                except ET.ParseError as error:
                    raise GenError("cannot read %s: %s" % (path.name, error))
                found = root.findall("macro")
                need(len(found) == 1, "%s: expected one macro" % path.name)
                name = found[0].get("name")
                need(name == path.stem, "%s: macro name differs from the file name" % path.name)
                need(name not in self.macros, "macro %s exists twice" % name)
                self.macros[name] = (source, data, found[0])


# --- The model ----------------------------------------------------------------

MACRO_NAME = re.compile(r"prod_([a-z]+)_([a-z0-9_]+)_macro")
MODULE_WARE = re.compile(r"module_([a-z]+)_prod_([a-z0-9_]+)_01")
TEXT_REF = re.compile(r"\{\d+,\d+\}")


class Module:
    """One production module of the game and what is generated from it."""


def method_id(key, race):
    return key if race is None else "%s_%s" % (key, race)


def method_text_id(key, race):
    index = 0 if race is None else RACES.index(race) + 1
    if key == RAW_KEY:
        return 1400 + 10 * index
    return 1200 + 10 * index + NANITE[key][0]


def text_ref(text_id):
    return "{%d,%d}" % (PAGE, text_id)


def method_keys():
    """(key, race) of every generated method, in output order."""
    keys = [(key, None) for key in NANITE]
    keys += [(key, race) for race in RACES for key in NANITE]
    keys += [(RAW_KEY, None)]
    keys += [(RAW_KEY, race) for race in RACES]
    return keys


def build_model(game):
    names = sorted(name for name in game.macros if "recycler" not in name)
    need(len(names) == EXPECTED_MODULES,
         "expected %d production modules, found %d" % (EXPECTED_MODULES, len(names)))

    components = {}
    for ware_id, ware in game.wares.items():
        for component in ware.findall("component"):
            components.setdefault(component.get("ref"), []).append(ware_id)

    for key, race in method_keys():
        need(method_id(key, race) not in game.methods,
             "the game already has a method %s" % method_id(key, race))

    vectors = RawVectors(game)
    modules = []
    for index, name in enumerate(names, 1):
        dlc, data, macro = game.macros[name]
        module = Module()
        module.m = index
        module.macro = name
        module.dlc = dlc
        module.data = data
        match = MACRO_NAME.fullmatch(name)
        need(match, "%s: unexpected macro name" % name)
        module.rc, module.stem = match.groups()

        identification = macro.findall("./properties/identification")
        need(len(identification) == 1, "%s: expected one identification" % name)
        module.name_ref = identification[0].get("name")
        module.short_ref = identification[0].get("shortname")
        need(module.name_ref and TEXT_REF.fullmatch(module.name_ref)
             and module.short_ref and TEXT_REF.fullmatch(module.short_ref),
             "%s: name and shortname must be text references" % name)

        queues = macro.findall("./properties/production/queue")
        need(len(queues) == 1 and queues[0].get("ware"), "%s: expected one queue ware" % name)
        module.product = queues[0].get("ware")
        bound = queues[0].get("method")
        productions = game.productions(module.product)
        module.race = bound if bound is not None and bound in productions else None
        module.source = productions.get(module.race or "default")
        need(module.source is not None, "%s has no default production" % module.product)
        where = "%s (%s)" % (module.product, module.race or "default")
        need(set(module.source.attrib) <= {"time", "amount", "method", "name", "tags"},
             "%s: unexpected production attributes" % where)
        need(module.source.get("time") is not None
             and module.source.get("amount") is not None,
             "%s: production without time or amount" % where)
        need({child.tag for child in module.source} <= {"primary", "effects"},
             "%s: unexpected production children" % where)
        module.inputs = primary_of(module.source, where)
        module.has_raw = any(ware not in RAW_WARES for ware, _ in module.inputs)

        wares = components.get(name, [])
        need(len(wares) == 1, "%s: expected one module ware, found %s" % (name, wares))
        module.ware_id = wares[0]
        match = MODULE_WARE.fullmatch(module.ware_id)
        need(match and match.group(1) == module.rc,
             "%s: unexpected module ware id %s" % (name, module.ware_id))
        module.ware_stem = match.group(2)
        module.ware = game.ware(module.ware_id)
        need(BUILD_METHOD not in game.productions(module.ware_id),
             "%s already has a %s production" % (module.ware_id, BUILD_METHOD))
        module.default = game.productions(module.ware_id).get("default")
        need(module.default is not None, "%s has no default production" % module.ware_id)
        need(set(module.default.attrib) == {"time", "amount", "method", "name"},
             "%s: unexpected attributes on the default production" % module.ware_id)
        need([child.tag for child in module.default] == ["primary"],
             "%s: unexpected children of the default production" % module.ware_id)
        module.build_inputs = primary_of(module.default, module.ware_id)
        need(module.build_inputs, "%s: no build inputs" % module.ware_id)
        research = module.ware.findall("research")
        need(len(research) == 1
             and [w.get("ware") for w in research[0].findall("./research/ware")] == [BASE_RESEARCH]
             and research[0].find("primary") is None,
             "%s: expected research %s only" % (module.ware_id, BASE_RESEARCH))
        module.research_time = research[0].get("time")
        need(module.research_time, "%s: research has no time" % module.ware_id)
        need(module.ware.find("price") is not None, "%s has no price" % module.ware_id)
        modules.append(module)

    race_modules = {module.macro: module.race for module in modules if module.race}
    need(race_modules == EXPECTED_RACE_MODULES,
         "race recipe modules differ from the expected ten: %s" % sorted(race_modules.items()))
    pairs = [(module.product, module.race) for module in modules]
    need(len(set(pairs)) == len(pairs), "two modules share a product recipe")
    return modules, vectors


def variants_of(module):
    return [key for key in VARIANTS if key != RAW_KEY or module.has_raw]


def each_variant(modules):
    for module in modules:
        for key in variants_of(module):
            yield module, key


def new_macro(module, key):
    return "prod_pla_%s_%s_%s_macro" % (module.rc, module.stem, key)


def new_ware(module, key):
    return "module_pla_%s_prod_%s_%s" % (module.rc, module.ware_stem, key)


def name_ids(module, key):
    base = 10000 + 100 * module.m
    offset = 90 if key == RAW_KEY else 10 * NANITE[key][0]
    return base + offset + 1, base + offset + 3


def description_id(key):
    return RAW_DESCRIPTION if key == RAW_KEY else NANITE[key][3]


# --- Writing XML --------------------------------------------------------------

def tags_attribute():
    return ' tags="%s"' % att(PRODUCTION_TAGS) if PRODUCTION_TAGS else ""


def method_lines():
    return ['\t\t<method id="%s" name="%s"%s />' % (
        method_id(key, race), text_ref(method_text_id(key, race)), tags_attribute())
        for key, race in method_keys()]


def product_production_lines(module, key, vectors):
    source = module.source
    where = "%s (%s)" % (module.product, module.race or "default")
    if key == RAW_KEY:
        time = source.get("time")
        inputs = vectors.expand(module.inputs)
        need(inputs, "%s: empty raw recipe" % where)
    else:
        time = decimal_text(number(source.get("time"), where) / NANITE[key][0])
        inputs = module.inputs
    lines = ['\t\t<production time="%s" amount="%s" method="%s" name="%s"%s>' % (
        att(time), att(source.get("amount")), method_id(key, module.race),
        text_ref(method_text_id(key, module.race)), tags_attribute())]
    if inputs:
        lines += primary_lines("\t\t\t", inputs)
    effects = source.find("effects")
    if effects is not None:
        lines.append("\t\t\t<effects>")
        for effect in effects:
            need(effect.tag == "effect" and len(effect) == 0,
                 "%s: unexpected effects child" % where)
            lines.append("\t\t\t\t<effect%s />" % attributes(effect))
        lines.append("\t\t\t</effects>")
    lines.append("\t\t</production>")
    return lines


def product_lines(modules, vectors):
    by_product = {}
    for module in modules:
        by_product.setdefault(module.product, []).append(module)

    def race_order(module):
        return 0 if module.race is None else RACES.index(module.race) + 1

    lines = []
    count = 0
    for product in sorted(by_product):
        group = sorted(by_product[product], key=race_order)
        if lines:
            lines.append("")
        lines.append("\t<add sel=\"//ware[@id='%s']\">" % att(product))
        for module in group:
            for key in NANITE:
                lines += product_production_lines(module, key, vectors)
                count += 1
        for module in group:
            if module.has_raw:
                lines += product_production_lines(module, RAW_KEY, vectors)
                count += 1
        lines.append("\t</add>")
    return lines, len(by_product), count


def build_recipe_lines(modules, vectors):
    lines = []
    count = 0
    for module in modules:
        if module.ware_id in BUILD_RECIPE_SKIP:
            continue
        if lines:
            lines.append("")
        lines.append("\t<add sel=\"//ware[@id='%s']\">" % att(module.ware_id))
        lines.append('\t\t<production time="%s" amount="%s" method="%s" name="%s">' % (
            att(module.default.get("time")), att(module.default.get("amount")),
            BUILD_METHOD, BUILD_METHOD_NAME))
        lines += primary_lines("\t\t\t", vectors.expand(module.build_inputs))
        lines.append("\t\t</production>")
        lines.append("\t</add>")
        count += 1
    return lines, count


def module_ware_lines(module, key, vectors):
    if key == RAW_KEY:
        factor, research = RAW_FACTOR, RAW_RESEARCH
    else:
        factor, research = NANITE[key][1], NANITE[key][2]
    ware = module.ware
    default = module.default
    price = ware.find("price")
    scaled = [(input_id, hu(amount * factor)) for input_id, amount in module.build_inputs]
    raw = vectors.expand(scaled)
    need(raw, "%s: empty raw build recipe" % module.ware_id)
    lines = ['\t\t<ware id="%s" name="%s" description="%s"%s>' % (
        new_ware(module, key), text_ref(name_ids(module, key)[0]),
        text_ref(description_id(key)), attributes(ware, ("id", "name", "description")))]
    lines.append('\t\t\t<price min="%d" average="%d" max="%d" />' % tuple(
        hu(number(price.get(part), module.ware_id) * factor)
        for part in ("min", "average", "max")))
    lines.append('\t\t\t<production time="%s" amount="%s" method="default" name="%s">' % (
        att(default.get("time")), att(default.get("amount")), att(default.get("name"))))
    lines += primary_lines("\t\t\t\t", scaled)
    lines.append("\t\t\t</production>")
    lines.append('\t\t\t<production time="%s" amount="%s" method="%s" name="%s">' % (
        att(default.get("time")), att(default.get("amount")), BUILD_METHOD, BUILD_METHOD_NAME))
    lines += primary_lines("\t\t\t\t", raw)
    lines.append("\t\t\t</production>")
    lines.append('\t\t\t<research time="%s">' % att(module.research_time))
    lines.append("\t\t\t\t<research>")
    lines.append('\t\t\t\t\t<ware ware="%s" />' % BASE_RESEARCH)
    lines.append('\t\t\t\t\t<ware ware="%s" />' % research)
    lines.append("\t\t\t\t</research>")
    lines.append("\t\t\t</research>")
    lines.append('\t\t\t<component ref="%s" amount="1" />' % new_macro(module, key))
    for restriction in ware.findall("restriction"):
        lines.append("\t\t\t<restriction%s />" % attributes(restriction))
    lines.append('\t\t\t<owner faction="player" />')
    lines.append("\t\t</ware>")
    return lines


def modules_region(modules, vectors):
    lines = []
    for module, key in each_variant(modules):
        if lines:
            lines.append("")
        lines += module_ware_lines(module, key, vectors)
    return lines


def index_lines(modules):
    return ['\t<entry name="%s" value="extensions\\%s\\%s\\%s" />' % (
        new_macro(module, key), EXTENSION, MACRO_FOLDER_WIN, new_macro(module, key))
        for module, key in each_variant(modules)]


def icon_lines(modules):
    lines = []
    for module, key in each_variant(modules):
        prefix = "extensions\\%s\\" % module.dlc if module.dlc else ""
        lines.append('\t<icon name="module_%s" texture="%sassets\\textures\\ui\\stationmodules\\'
                     '%s.tga" height="256" width="256"></icon>'
                     % (new_macro(module, key), prefix, module.macro))
    return lines


def project_lines(modules):
    lines = []
    for module, key in each_variant(modules):
        lines.append('    <Xml Include="%s\\%s.xml">' % (MACRO_FOLDER_WIN, new_macro(module, key)))
        lines.append("      <DeploymentContent>true</DeploymentContent>")
        lines.append("    </Xml>")
    return lines


def filter_lines(modules):
    return ['    <Xml Include="%s\\%s.xml" />' % (MACRO_FOLDER_WIN, new_macro(module, key))
            for module, key in each_variant(modules)]


def list_lines(modules):
    raw = [module for module in modules if module.has_raw]
    lists = [("$Bases", [m.ware_id for m in modules])]
    for tier, key in enumerate(NANITE, 1):
        lists.append(("$Tier%d" % tier, [new_ware(m, key) for m in modules]))
    lists.append(("$RawBases", [m.ware_id for m in raw]))
    lists.append(("$RawMods", [new_ware(m, RAW_KEY) for m in raw]))
    lines = ['\t\t\t\t<set_value name="%s" exact="[%s]"/>' % (
        name, ", ".join("ware." + ware for ware in wares)) for name, wares in lists]
    return lines, lists


def text_lines(game, modules):
    lines = []
    for key, race in method_keys():
        if race is None and key == RAW_KEY:
            text = "(Raw)%s" % RAW_SUFFIX
        elif race is None:
            speed = NANITE[key][0]
            text = "(Nanite x%d)%s %s" % (speed, text_ref(1001), text_ref(1100 + speed))
        else:
            race_name = game.methods.get(race)
            need(race_name and TEXT_REF.fullmatch(race_name),
                 "method %s has no text reference as its name" % race)
            if key == RAW_KEY:
                text = "%s %s" % (race_name, RAW_SUFFIX)
            else:
                text = "%s %s %s" % (race_name, text_ref(1001), text_ref(1100 + NANITE[key][0]))
        lines.append('\t\t<t id="%d">%s</t>' % (method_text_id(key, race), text))
    methods = len(lines)
    for module, key in each_variant(modules):
        name_id, short_id = name_ids(module, key)
        if key == RAW_KEY:
            label, suffix = RAW_LABEL, RAW_SUFFIX
        else:
            label, suffix = NANITE[key][5], NANITE[key][4]
        stem = module.macro[:-len("_macro")]
        lines.append('\t\t<t id="%d">(%s %s)%s %s</t>'
                     % (name_id, stem, label, module.name_ref, suffix))
        lines.append('\t\t<t id="%d">(%s %s short)%s %s</t>'
                     % (short_id, stem, label, module.short_ref, suffix))
    ids = [re.search(r'id="(\d+)"', line).group(1) for line in lines]
    need(len(set(ids)) == len(ids), "generated text ids are not unique")
    return lines, methods, len(lines) - methods


# --- Macro files --------------------------------------------------------------

def macro_bytes(module, key):
    """The game's macro file with the name, texts and queue method replaced."""
    name_id, short_id = name_ids(module, key)
    where = module.macro
    lines = module.data.split(b"\n")
    if len(lines) > 1 and lines[1].startswith(b"<!--Exported by"):
        del lines[1]

    def between(text):
        return lambda match: match.group(1) + text.encode("utf-8") + match.group(2)

    edit_once(lines, rb'(<macro name=")' + re.escape(module.macro.encode("utf-8")) + rb'(")',
              between(new_macro(module, key)), where + " macro name")
    hits = [i for i, line in enumerate(lines) if b"<identification " in line]
    need(len(hits) == 1, "%s: expected one identification line" % where)
    row = [lines[hits[0]]]
    for attribute, value in (("name", text_ref(name_id)), ("shortname", text_ref(short_id)),
                             ("description", text_ref(description_id(key)))):
        edit_once(row, rb'( ' + attribute.encode("ascii") + rb'=")[^"]*(")', between(value),
                  "%s identification %s" % (where, attribute))
    lines[hits[0]] = row[0]
    queue = '<queue ware="%s" method="%s" />' % (att(module.product), method_id(key, module.race))
    edit_once(lines, rb'<queue ware="' + re.escape(module.product.encode("utf-8")) + rb'"[^<>]*/>',
              lambda match: queue.encode("utf-8"), where + " queue")
    return b"\n".join(lines)


# --- Regions ------------------------------------------------------------------

def generate(game_folder, mod):
    """Returns ({path: bytes}, [stale macro paths], [notes], count table)."""
    game = ModuleGame(game_folder)
    modules, vectors = build_model(game)

    methods = method_lines()
    products, product_blocks, productions = product_lines(modules, vectors)
    recipes, recipe_count = build_recipe_lines(modules, vectors)
    wares = modules_region(modules, vectors)
    index = index_lines(modules)
    icons = icon_lines(modules)
    project = project_lines(modules)
    filters = filter_lines(modules)
    lists, list_values = list_lines(modules)
    texts, method_texts, name_texts = text_lines(game, modules)
    variants = list(each_variant(modules))
    raw_count = sum(1 for _, key in variants if key == RAW_KEY)

    regions = [
        (mod / "libraries" / "wares.xml", True, [
            ("methods", methods), ("products", products),
            ("buildrecipes", recipes), ("modules", wares)]),
        (mod / "index" / "macros.xml", True, [("index", index)]),
        (mod / "libraries" / "icons.xml", True, [("icons", icons)]),
        (mod / "VS_PlayerShipyard.vcxproj", True, [("macros", project)]),
        (mod / "VS_PlayerShipyard.vcxproj.filters", True, [("macros", filters)]),
        (mod / "md" / "playershipyard_nanite.xml", True, [("lists", lists)]),
        # The text file is kept out of the published repository; without it the
        # other files are still generated.
        (mod / "t" / "0001.xml", False, [("texts", texts)]),
    ]
    output, notes = apply_regions(mod, regions, TASK, SCRIPT)

    macro_folder = mod.joinpath(*MACRO_FOLDER)
    written = set()
    for module, key in variants:
        path = macro_folder / (new_macro(module, key) + ".xml")
        need(path.name not in written, "macro %s is generated twice" % path.name)
        need(path.stem not in game.macros, "macro %s exists in the game" % path.stem)
        output[path] = macro_bytes(module, key)
        written.add(path.name)
    stale = []
    if macro_folder.is_dir():
        stale = sorted((p for p in macro_folder.iterdir()
                        if OWN_MACRO_NAME.fullmatch(p.name) and p.is_file()
                        and p.name not in written), key=lambda p: p.name)

    table = [
        ("Production modules of the game", len(modules)),
        ("  with a race recipe", sum(1 for m in modules if m.race)),
        ("  with a raw module", raw_count),
        ("Method declarations", len(methods)),
        ("Product <add> blocks", product_blocks),
        ("Product productions", productions),
        ("  nanite", productions - raw_count),
        ("  raw", raw_count),
        ("Build recipes on game module wares", recipe_count),
        ("New module wares", len(variants)),
        ("New macros", len(written)),
        ("Index entries", len(index)),
        ("Icon entries", len(icons)),
        ("Project items", len(project) // 3),
        ("Filter items", len(filters)),
        ("md lists (entries)", ", ".join("%s %d" % (n, len(v)) for n, v in list_values)),
        ("Texts: method names", method_texts),
        ("Texts: module names", name_texts),
        ("Stale macro files", len(stale)),
    ]
    return output, stale, notes, table


def main(argv=None):
    return run("Generates the nanite and raw production modules of VS_PlayerShipyard "
               "from the files of the installed game.", generate, __file__, argv)


if __name__ == "__main__":
    sys.exit(main())
