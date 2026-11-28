#!/usr/bin/env python3
"""Generates the Mk2 ships and the XL build module of VS_PlayerShipyard.

For every ship of the installed game that the player can buy a blueprint of
(see candidates() for the exact filter) and that lies in SCOPE, and for every
ship in EXTRA_SHIPS, this script writes a Mk2 copy:

  * a ship ware with the price and the build materials scaled up and a
    raw-resource build recipe (build method "player"); with PRODUCTION_RESEARCH
    also the nanite research of its size class on both recipes;
  * a copy of the ship's macro with more hull and less mass, inertia and drag;
    for trade and mining ships also a copy of the storage macro with more cargo;
  * the index entry, icon, project items, name text and the lists the md script
    playershipyard_mk2.xml grants the blueprints from.

It also writes the mod's XL ship build module: a ware built from the game's
generic and Terran XL build modules and a copy of the Terran module's macro.

Nothing of the game is stored in this script: recipes, prices, macro files and
text references are read from the game folder given with --game. That folder
must hold the unpacked game files (libraries/wares.xml, index/macros.xml,
assets/..., and the same below extensions/ego_dlc_*).

Usage:
    python gen_mk2_ships.py --game <unpacked game folder>
    python gen_mk2_ships.py --game <unpacked game folder> --check

The output goes into marked regions of the mod's existing files

    <!--GENERATED:010:<name> BEGIN (tools\\gen_mk2_ships.py, do not edit)-->
    <!--GENERATED:010:<name> END-->

and into assets/units/size_<s|m|l|xl>/macros/ and
assets/structures/buildmodule/macros/. Only the lines between a marker pair are
replaced. --check writes nothing and exits with 1 when a file differs from what
would be generated. Standard library only (plus genlib.py next to this script);
the result depends on nothing but the game files, the files of the mod and the
switches below.

Files named ship_pla_<race>_<s|m|l|xl>_<...>_mk2_macro.xml or
storage_pla_<race>_<s|m|l|xl>_<...>_mk2_macro.xml in assets/units/size_*/macros/
belong to this script: a run without --check deletes, without asking, every
file of that shape it did not write. <race> is the game's race code of the
copied ship (arg, par, ...); the mod's own ships, named ship_pla_<s|m|l|xl>_...,
have none and are never touched.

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
    from genlib import (Game, GenError, RawVectors, apply_regions, att, attributes, edit_once,
                        hu, need, number, parse_xml, primary_lines, primary_of, run)
except ImportError as error:
    print("ERROR: cannot load genlib.py, which must lie next to this script: %s" % error,
          file=sys.stderr)
    sys.exit(2)

# --- Switches -----------------------------------------------------------------

# Which candidates get a Mk2 copy: "capital_combat" (L and XL ships whose
# primary purpose is "fight") or "all".
SCOPE = "capital_combat"

# True puts the nanite research on both productions of a Mk2 ware, so the
# build menu shows it as a requirement. It is off because the game's ship
# build menu treats a ship with a production research as a one-off: it hides
# the amount selector and allows one such ship per order. With False the gate
# is the md script alone, which grants a Mk2 blueprint only after the research.
PRODUCTION_RESEARCH = False

# Hull and cargo are multiplied by STAT; mass, inertia and drag are divided by
# it. Build materials are multiplied by STAT, the price by PRICE.
STAT = Fraction(23, 20)
PRICE = Fraction(3, 2)

# Nanite research tier by ship class.
TIER = {"ship_s": 1, "ship_m": 1, "ship_l": 2, "ship_xl": 3}

# Primary purposes of the ships whose cargo space grows.
CARGO_PURPOSES = ("trade", "mine")

# --- Constants of the mod -----------------------------------------------------

EXTENSION = "PlayerShipyard"
PAGE = 414163
TASK = "010"
SCRIPT = "gen_mk2_ships.py"

MK2_SUFFIX = "{20111,201}"
MK2_LABEL = "Mk2"
MK2_TAGS = "ship nocustomgamestart"
RESEARCH = "research_pla_nanite_%02d"
BUILD_METHOD = "player"
BUILD_METHOD_NAME = "{414157,101}"

# Tags, maker races and owners that keep a ship out of the candidates.
EXCLUDED_TAGS = ("noplayerbuild", "noplayerblueprint", "noblueprint", "limited",
                 "hiddenwithoutlicence", "onlyownerbuild")
EXCLUDED_RACES = ("xenon", "khaak")
NO_OWNER = "ownerless"

# Ships that get a Mk2 copy in every SCOPE although their only owner in the
# game is "ownerless": ships of the Timelines extension, whose build limit and
# custom-start exclusion VS_DLCPatches lifts (their blueprints come through
# Timelines play). They are no candidates: their name texts are numbered from
# EXTRA_TEXT_ID + 1 in the order given here, so the text ids of the candidates
# stay as they are.
EXTRA_SHIPS = ("ship_ter_l_flagship_01_a", "ship_ter_m_corvette_02_a")
EXTRA_TEXT_ID = 2000

# Expected shape of the game data (X4 9.00 with the Boron, Split, Terran,
# Pirate and Timelines extensions; Timelines adds no candidate). The script
# stops when the game differs.
EXPECTED_CANDIDATES = {"ship_s": 65, "ship_m": 58, "ship_l": 62, "ship_xl": 32}
EXPECTED_IN_SCOPE = {"capital_combat": 27, "all": 217}

# The XL ship build module: name, description, default recipe and research
# from the generic module; price and race recipe from the race module, whose
# macro is copied.
XL_WARE = "module_pla_build_xl_01"
XL_MACRO = "buildmodule_pla_ships_xl_macro"
XL_GENERIC_WARE = "module_gen_build_xl_01"
XL_RACE_WARE = "module_ter_build_xl_01"
XL_RACE_METHOD = "terran"
XL_RACE_MACRO = "buildmodule_ter_ships_xl_macro"
XL_RACE = "terran"
XL_REMOVED_SET = "piratebase"
XL_RESEARCH = "research_module_build"
XL_LICENCE = "station_gen_basic"
XL_FOLDER = ("assets", "structures", "buildmodule", "macros")

UNITS_FOLDER = ("assets", "units")
# File names of the macros this script owns: a race code and a size follow
# "pla_". The mod's hand-made ships have no race code and do not match.
OWN_MACRO_NAME = re.compile(
    r"(ship|storage)_pla_[a-z]+_(s|m|l|xl)_[a-z0-9_]+_mk2_macro\.xml")

SHIP_WARE = re.compile(r"ship_([a-z]+)_([a-z0-9_]+)")
TEXT_REF = re.compile(r"\{\d+, ?\d+\}")
INERTIA = ("pitch", "yaw", "roll")
DRAG = ("forward", "reverse", "horizontal", "vertical", "pitch", "yaw", "roll")


# --- Arithmetic ---------------------------------------------------------------

def decimal3(value):
    """A non-negative rational rounded half up to 3 decimals, no trailing zeros."""
    whole, rest = divmod(hu(Fraction(value) * 1000), 1000)
    return ("%d.%03d" % (whole, rest)).rstrip("0").rstrip(".")


# --- Reading the game ---------------------------------------------------------

class MacroIndex:
    """Macro name -> file, through index/macros.xml of the game and its extensions."""

    def __init__(self, game):
        self.folder = game.folder
        self.values = {}
        for root_folder in [game.folder] + game.dlcs:
            path = root_folder / "index" / "macros.xml"
            if not path.is_file():
                continue
            root = parse_xml(path)
            need(root.tag == "index", "%s: expected an <index>" % path.name)
            for entry in root.findall("entry"):
                self.values.setdefault(entry.get("name"), set()).add(entry.get("value"))
        need(self.values, "no index/macros.xml in the --game folder")

    def __contains__(self, name):
        return name in self.values

    def read(self, name):
        """(extension name or "", bytes, <macro> element, folder parts) of a macro."""
        values = self.values.get(name, ())
        need(len(values) == 1, "macro %s: expected one index entry, found %d"
             % (name, len(values)))
        parts = next(iter(values)).split("\\")
        need(all(part and part not in (".", "..") and "/" not in part and ":" not in part
                 for part in parts), "macro %s: unexpected index value" % name)
        source = parts[1] if parts[0] == "extensions" and len(parts) > 2 else ""
        path = self.folder.joinpath(*parts[:-1]) / (parts[-1] + ".xml")
        try:
            data = path.read_bytes()
            root = ET.fromstring(data)
        except (OSError, ET.ParseError) as error:
            raise GenError("cannot read %s.xml: %s" % (parts[-1], error))
        found = root.findall("macro")
        need(len(found) == 1 and found[0].get("name") == name == path.stem,
             "%s: expected one macro named like the file" % path.name)
        return source, data, found[0], parts[:-1]


def dependencies(mod):
    """Ids of the extensions this mod cannot run without.

    A dependency without the optional attribute is a required one.
    """
    root = parse_xml(mod / "content.xml")
    result = [node.get("id") for node in root.findall("dependency")
              if node.get("optional", "false") == "false"]
    need(result, "content.xml names no required extension")
    return result


# --- The model ----------------------------------------------------------------

class Ship:
    """One ship of the game and what is generated from it."""


def one(parent, path, where):
    found = parent.findall(path)
    need(len(found) == 1, "%s: expected one <%s>" % (where, path.split("/")[-1]))
    return found[0]


def candidates(game, index, required):
    """(number of ship wares, [Ship], [extra Ship]) of the game, sorted by ware id.

    A candidate passes these tests, in this order:
      1. transport "ship" and the tag "ship";
      2. macro class ship_s, ship_m, ship_l or ship_xl;
      3. none of EXCLUDED_TAGS;
      4. maker race outside EXCLUDED_RACES;
      5. an owner other than "ownerless";
      6. declared by the base game or by an extension this mod requires;
      7. a "default" production.

    The extra ships are those of EXTRA_SHIPS (ships of the Timelines extension).
    Each must pass every test but the 5th, which it must fail.
    """
    total = 0
    ships = []
    extras = []
    for ware_id in EXTRA_SHIPS:
        need(ware_id in game.wares, "%s of EXTRA_SHIPS is no ware of the game" % ware_id)
    for ware_id in sorted(game.wares):
        ware = game.wares[ware_id]
        extra = ware_id in EXTRA_SHIPS
        if ware.get("transport") != "ship":
            need(not extra, "%s of EXTRA_SHIPS fails test 1: its transport is not \"ship\""
                 % ware_id)
            continue
        total += 1
        tags = (ware.get("tags") or "").split()
        if "ship" not in tags:
            need(not extra, "%s of EXTRA_SHIPS fails test 1: it has no tag \"ship\"" % ware_id)
            continue
        ship = Ship()
        ship.ware_id = ware_id
        ship.ware = ware
        ship.macro = one(ware, "component", ware_id).get("ref")
        ship.dlc, ship.data, ship.root, ship.folder = index.read(ship.macro)
        ship.cls = ship.root.get("class")
        if ship.cls not in TIER:
            need(not extra, "%s of EXTRA_SHIPS fails test 2: its macro class is %s"
                 % (ware_id, ship.cls))
            continue
        if any(tag in EXCLUDED_TAGS for tag in tags):
            need(not extra, "%s of EXTRA_SHIPS fails test 3: it has the tag %s"
                 % (ware_id, ", ".join(tag for tag in tags if tag in EXCLUDED_TAGS)))
            continue
        identification = one(ship.root, "./properties/identification", ship.macro)
        if identification.get("makerrace") in EXCLUDED_RACES:
            need(not extra, "%s of EXTRA_SHIPS fails test 4: its maker race is %s"
                 % (ware_id, identification.get("makerrace")))
            continue
        if all(owner.get("faction") == NO_OWNER for owner in ware.findall("owner")):
            if not extra:
                continue
        else:
            need(not extra, "%s has an owner in the game; take it out of EXTRA_SHIPS" % ware_id)
        if game.sources[ware_id] and game.sources[ware_id] not in required:
            need(not extra, "%s of EXTRA_SHIPS comes from the extension %s, which must be"
                 " a required dependency in content.xml" % (ware_id, game.sources[ware_id]))
            continue
        ship.default = game.productions(ware_id).get("default")
        if ship.default is None:
            need(not extra, "%s of EXTRA_SHIPS fails test 7: it has no \"default\" production"
                 % ware_id)
            continue
        (extras if extra else ships).append(ship)

    found = {cls: sum(1 for ship in ships if ship.cls == cls) for cls in TIER}
    need(found == EXPECTED_CANDIDATES,
         "expected the candidates %s, found %s" % (EXPECTED_CANDIDATES, found))
    for ordinal, ship in enumerate(ships, 1):
        ship.text_id = 1000 + ordinal
    need([ship.ware_id for ship in extras] == sorted(EXTRA_SHIPS),
         "expected the extra ships %s, found %s"
         % (sorted(EXTRA_SHIPS), [ship.ware_id for ship in extras]))
    need(1000 + len(ships) <= EXTRA_TEXT_ID, "the text ids of the candidates reach EXTRA_TEXT_ID")
    for ship in extras:
        ship.text_id = EXTRA_TEXT_ID + 1 + EXTRA_SHIPS.index(ship.ware_id)
    return total, ships, extras


def in_scope(ship):
    if SCOPE == "all":
        return True
    need(SCOPE == "capital_combat", "unknown SCOPE '%s'" % SCOPE)
    return ship.cls in ("ship_l", "ship_xl") and ship.purpose == "fight"


def build_model(game, index, required):
    total, ships, extras = candidates(game, index, required)
    for ship in ships + extras:
        ship.purpose = one(ship.root, "./properties/purpose", ship.macro).get("primary")
        need(ship.purpose, "%s: no primary purpose" % ship.macro)
    by_class = {cls: sum(1 for ship in ships if ship.cls == cls) for cls in TIER}
    ships = [ship for ship in ships if in_scope(ship)]
    need(len(ships) == EXPECTED_IN_SCOPE[SCOPE],
         "expected %d ships in scope '%s', found %d"
         % (EXPECTED_IN_SCOPE[SCOPE], SCOPE, len(ships)))
    # The extra ships join in any scope.
    ships = sorted(ships + extras, key=lambda ship: ship.ware_id)

    for ship in ships:
        where = ship.ware_id
        ware = ship.ware
        match = SHIP_WARE.fullmatch(where)
        need(match and match.group(1) != "pla", "%s: unexpected ship ware id" % where)
        need(ship.macro == where + "_macro", "%s: unexpected macro name %s" % (where, ship.macro))
        ship.new_ware = "ship_pla_%s_%s_mk2" % match.groups()
        ship.new_macro = ship.new_ware + "_macro"
        ship.new_storage = "storage_pla_%s_%s_mk2_macro" % match.groups()
        need(OWN_MACRO_NAME.fullmatch(ship.new_macro + ".xml")
             and OWN_MACRO_NAME.fullmatch(ship.new_storage + ".xml"),
             "%s: the Mk2 macro names lack a race code and a size" % where)
        # The folder name ends up in the icon's texture path.
        need(ship.dlc == "" or ship.dlc in required,
             "%s: the macro lies in an extension this mod does not require" % ship.macro)
        size = "size_" + ship.cls[len("ship_"):]
        need(ship.folder[-3:] == list(UNITS_FOLDER[1:]) + [size, "macros"],
             "%s: unexpected macro folder" % ship.macro)
        ship.folder = UNITS_FOLDER + (size, "macros")
        ship.research = RESEARCH % TIER[ship.cls]

        need(set(ware.attrib) <= {"id", "name", "description", "group", "transport",
                                  "volume", "tags"}
             and ware.get("name") and ware.get("description"),
             "%s: unexpected ware attributes" % where)
        need(TEXT_REF.fullmatch(ware.get("name")), "%s: the name is no text reference" % where)
        need({child.tag for child in ware}
             <= {"price", "production", "component", "restriction", "owner"},
             "%s: unexpected ware children" % where)
        ship.price = one(ware, "price", where)
        need(set(ship.price.attrib) == {"min", "average", "max"},
             "%s: unexpected price attributes" % where)
        need(set(ship.default.attrib) == {"time", "amount", "method", "name"},
             "%s: unexpected attributes on the default production" % where)
        need([child.tag for child in ship.default] == ["primary"],
             "%s: unexpected children of the default production" % where)
        inputs = primary_of(ship.default, where)
        need(inputs, "%s: no build inputs" % where)
        ship.inputs = [(input_id, hu(amount * STAT)) for input_id, amount in inputs]

        properties = one(ship.root, "properties", ship.macro)
        ship.hull = one(properties, "hull", ship.macro).get("max")
        need(ship.hull, "%s: no hull" % ship.macro)
        physics = one(properties, "physics", ship.macro)
        inertia = one(physics, "inertia", ship.macro)
        drag = one(physics, "drag", ship.macro)
        need(set(physics.attrib) == {"mass"} and set(inertia.attrib) == set(INERTIA)
             and set(drag.attrib) == set(DRAG), "%s: unexpected physics" % ship.macro)
        ship.physics = [(b"<physics ", ["mass"], physics), (b"<inertia ", INERTIA, inertia),
                        (b"<drag ", DRAG, drag)]

        ship.storage = None
        if ship.purpose in CARGO_PURPOSES:
            storages = [macro.get("ref")
                        for macro in ship.root.findall("./connections/connection/macro")
                        if (macro.get("ref") or "").startswith("storage_")]
            need(len(storages) == 1, "%s: expected one storage macro" % ship.macro)
            ship.storage = storages[0]
            _, ship.storage_data, storage, _ = index.read(ship.storage)
            need(storage.get("class") == "storage", "%s is no storage" % ship.storage)
            ship.cargo = one(storage, "./properties/cargo", ship.storage).get("max")
            need(ship.cargo, "%s: no cargo" % ship.storage)

    for names, what in (([ship.new_ware for ship in ships], "ware"),
                        ([ship.new_macro for ship in ships], "macro"),
                        ([ship.storage for ship in ships if ship.storage], "storage source")):
        need(len(set(names)) == len(names), "a %s is generated twice" % what)
    for ship in ships:
        need(ship.new_ware not in game.wares, "ware %s exists in the game" % ship.new_ware)
        need(ship.new_macro not in index and ship.new_storage not in index,
             "a macro of %s exists in the game" % ship.new_ware)
    return total, by_class, len(extras), ships


class XlModule:
    """The XL build module: what the game's two modules contribute."""

    def __init__(self, game, index, required):
        self.generic = game.ware(XL_GENERIC_WARE)
        self.race = game.ware(XL_RACE_WARE)
        need(game.sources[XL_GENERIC_WARE] == "" and game.sources[XL_RACE_WARE] in required,
             "the XL build modules come from an unexpected extension")
        need(XL_WARE not in game.wares and XL_MACRO not in index,
             "the game already has %s" % XL_WARE)
        need(set(self.generic.attrib) == {"id", "name", "description", "transport",
                                          "volume", "tags"},
             "%s: unexpected ware attributes" % XL_GENERIC_WARE)

        self.default = game.productions(XL_GENERIC_WARE).get("default")
        self.race_default = game.productions(XL_RACE_WARE).get("default")
        for ware_id, production in ((XL_GENERIC_WARE, self.default),
                                    (XL_RACE_WARE, self.race_default)):
            need(production is not None, "%s has no default production" % ware_id)
            need(set(production.attrib) == {"time", "amount", "method", "name"},
                 "%s: unexpected attributes on the default production" % ware_id)
            need([child.tag for child in production] == ["primary"],
                 "%s: unexpected children of the default production" % ware_id)
        self.inputs = primary_of(self.default, XL_GENERIC_WARE)
        self.race_inputs = primary_of(self.race_default, XL_RACE_WARE)
        need(self.inputs and self.race_inputs, "an XL build module has no build inputs")
        need(game.methods.get(XL_RACE_METHOD) == self.race_default.get("name"),
             "%s is not built with the method %s" % (XL_RACE_WARE, XL_RACE_METHOD))
        need(self.default.get("time") == self.race_default.get("time")
             and self.default.get("amount") == self.race_default.get("amount"),
             "the XL build modules differ in build time or amount")

        self.price = one(self.race, "price", XL_RACE_WARE)
        need(set(self.price.attrib) == {"min", "average", "max"},
             "%s: unexpected price attributes" % XL_RACE_WARE)
        research = one(self.generic, "research", XL_GENERIC_WARE)
        need([w.get("ware") for w in research.findall("./research/ware")] == [XL_RESEARCH]
             and research.find("primary") is None and research.get("time"),
             "%s: expected research %s only" % (XL_GENERIC_WARE, XL_RESEARCH))
        self.research_time = research.get("time")

        need(one(self.race, "component", XL_RACE_WARE).get("ref") == XL_RACE_MACRO,
             "%s: unexpected macro" % XL_RACE_WARE)
        self.dlc, self.data, macro, folder = index.read(XL_RACE_MACRO)
        need(self.dlc in required and folder[2:] == list(XL_FOLDER),
             "%s: unexpected location" % XL_RACE_MACRO)
        need(macro.get("class") == "buildmodule", "%s is no build module" % XL_RACE_MACRO)
        need(one(macro, "./properties/identification", XL_RACE_MACRO).get("makerrace") == XL_RACE,
             "%s: unexpected maker race" % XL_RACE_MACRO)


# --- Writing XML --------------------------------------------------------------

def text_ref(text_id):
    return "{%d,%d}" % (PAGE, text_id)


def price_line(price, factor, where):
    return '\t\t\t<price min="%d" average="%d" max="%d" />' % tuple(
        hu(number(price.get(part), where) * factor) for part in ("min", "average", "max"))


def ship_ware_lines(ship, vectors):
    replaced = {"id": ship.new_ware, "name": text_ref(ship.text_id), "tags": MK2_TAGS}
    lines = ["\t\t<ware%s>" % "".join(
        ' %s="%s"' % (name, att(replaced.get(name, value)))
        for name, value in ship.ware.attrib.items() if name != "group")]
    lines.append(price_line(ship.price, PRICE, ship.ware_id))
    raw = vectors.expand(ship.inputs)
    need(raw, "%s: empty raw build recipe" % ship.ware_id)
    default = ship.default
    for method, name, inputs in (("default", default.get("name"), ship.inputs),
                                 (BUILD_METHOD, BUILD_METHOD_NAME, raw)):
        lines.append('\t\t\t<production time="%s" amount="%s" method="%s" name="%s">' % (
            att(default.get("time")), att(default.get("amount")), method, att(name)))
        lines += primary_lines("\t\t\t\t", inputs)
        if PRODUCTION_RESEARCH:
            lines.append("\t\t\t\t<research>")
            lines.append('\t\t\t\t\t<ware ware="%s" />' % ship.research)
            lines.append("\t\t\t\t</research>")
        lines.append("\t\t\t</production>")
    lines.append('\t\t\t<component ref="%s" amount="1" />' % ship.new_macro)
    for restriction in ship.ware.findall("restriction"):
        lines.append("\t\t\t<restriction%s />" % attributes(restriction))
    lines.append('\t\t\t<owner faction="player" />')
    lines.append("\t\t</ware>")
    return lines


def ships_region(ships, vectors):
    lines = []
    for ship in ships:
        if lines:
            lines.append("")
        lines += ship_ware_lines(ship, vectors)
    return lines


def xl_ware_lines(xl, vectors):
    default = xl.default
    raw = vectors.expand(xl.inputs)
    need(raw, "%s: empty raw build recipe" % XL_GENERIC_WARE)
    lines = ['\t\t<ware id="%s"%s>' % (XL_WARE, attributes(xl.generic, ("id",)))]
    lines.append(price_line(xl.price, 1, XL_RACE_WARE))
    for method, name, inputs in (("default", default.get("name"), xl.inputs),
                                 (XL_RACE_METHOD, xl.race_default.get("name"), xl.race_inputs),
                                 (BUILD_METHOD, BUILD_METHOD_NAME, raw)):
        lines.append('\t\t\t<production time="%s" amount="%s" method="%s" name="%s">' % (
            att(default.get("time")), att(default.get("amount")), method, att(name)))
        lines += primary_lines("\t\t\t\t", inputs)
        lines.append("\t\t\t</production>")
    lines.append('\t\t\t<research time="%s">' % att(xl.research_time))
    lines.append("\t\t\t\t<research>")
    lines.append('\t\t\t\t\t<ware ware="%s" />' % XL_RESEARCH)
    lines.append("\t\t\t\t</research>")
    lines.append("\t\t\t</research>")
    lines.append('\t\t\t<component ref="%s" amount="1" />' % XL_MACRO)
    lines.append('\t\t\t<restriction licence="%s" />' % XL_LICENCE)
    lines.append('\t\t\t<owner faction="player" />')
    lines.append("\t\t</ware>")
    return lines


def new_macros(ships):
    """[(folder parts, macro name)] of every generated macro, in output order."""
    result = [(XL_FOLDER, XL_MACRO)]
    for ship in ships:
        result.append((ship.folder, ship.new_macro))
        if ship.storage:
            result.append((ship.folder, ship.new_storage))
    return result


def index_lines(ships):
    return ['\t<entry name="%s" value="extensions\\%s\\%s\\%s" />' % (
        name, EXTENSION, "\\".join(folder), name) for folder, name in new_macros(ships)]


def icon_line(kind, name, dlc, folder, texture):
    prefix = "extensions\\%s\\" % att(dlc) if dlc else ""
    return ('\t<icon name="%s_%s" texture="%sassets\\textures\\ui\\%s\\%s.tga" '
            'height="256" width="256"></icon>' % (kind, name, prefix, folder, texture))


def icon_lines(ships, xl):
    lines = [icon_line("module", XL_MACRO, xl.dlc, "stationmodules", XL_RACE_MACRO)]
    lines += [icon_line("ship", ship.new_macro, ship.dlc, "ships", ship.macro) for ship in ships]
    return lines


def project_lines(ships):
    lines = []
    for folder, name in new_macros(ships):
        lines.append('    <Xml Include="%s\\%s.xml">' % ("\\".join(folder), name))
        lines.append("      <DeploymentContent>true</DeploymentContent>")
        lines.append("    </Xml>")
    return lines


def filter_lines(ships):
    return ['    <Xml Include="%s\\%s.xml" />' % ("\\".join(folder), name)
            for folder, name in new_macros(ships)]


def list_lines(ships):
    lists = [("$Bases", [ship.ware_id for ship in ships]),
             ("$Mk2", [ship.new_ware for ship in ships]),
             ("$Research", [ship.research for ship in ships])]
    lines = ['\t\t\t\t<set_value name="%s" exact="[%s]"/>' % (
        name, ", ".join("ware." + ware for ware in wares)) for name, wares in lists]
    return lines, lists


def text_lines(ships):
    ids = [ship.text_id for ship in ships]
    need(len(set(ids)) == len(ids), "generated text ids are not unique")
    return ['\t\t<t id="%d">(%s %s)%s %s</t>' % (
        ship.text_id, ship.ware_id, MK2_LABEL, ship.ware.get("name"), MK2_SUFFIX)
        for ship in ships]


# --- Macro files --------------------------------------------------------------

def between(text):
    return lambda match: match.group(1) + text.encode("utf-8") + match.group(2)


def source_lines(data, where):
    """The lines of a game macro file without the exporter's comment in line 2."""
    lines = data.split(b"\n")
    need(len(lines) > 1 and lines[1].startswith(b"<!--Exported by"),
         "%s: line 2 is not the exporter's comment" % where)
    del lines[1]
    return lines


def edit_name(lines, old, new, where):
    edit_once(lines, rb'(<macro name=")' + re.escape(old.encode("utf-8")) + rb'(")',
              between(new), where + " macro name")


def edit_attributes(lines, marker, values, where):
    """Replaces attribute values in the one line that holds the marker."""
    hits = [i for i, line in enumerate(lines) if marker in line]
    need(len(hits) == 1, "%s: expected one %s line" % (where, marker.decode("ascii")))
    row = [lines[hits[0]]]
    for attribute, value in values:
        edit_once(row, rb'( ' + attribute.encode("ascii") + rb'=")[^"]*(")', between(value),
                  "%s %s%s" % (where, marker.decode("ascii"), attribute))
    lines[hits[0]] = row[0]


def ship_macro_bytes(ship):
    """The game's ship macro with the name, hull and physics replaced."""
    where = ship.macro
    lines = source_lines(ship.data, where)
    edit_name(lines, ship.macro, ship.new_macro, where)
    edit_attributes(lines, b"<identification ", [("name", text_ref(ship.text_id))], where)
    edit_attributes(lines, b"<hull ", [("max", str(hu(number(ship.hull, where) * STAT)))], where)
    for marker, names, element in ship.physics:
        edit_attributes(lines, marker, [
            (name, decimal3(number(element.get(name), where) / STAT)) for name in names], where)
    if ship.storage:
        edit_once(lines, rb'(<macro ref=")' + re.escape(ship.storage.encode("utf-8")) + rb'(")',
                  between(ship.new_storage), where + " storage connection")
    return b"\n".join(lines)


def storage_macro_bytes(ship):
    """The game's storage macro with the name and the cargo space replaced."""
    where = ship.storage
    lines = source_lines(ship.storage_data, where)
    edit_name(lines, ship.storage, ship.new_storage, where)
    edit_attributes(lines, b"<cargo ", [("max", str(hu(number(ship.cargo, where) * STAT)))], where)
    return b"\n".join(lines)


def xl_macro_bytes(xl):
    """The race's build module macro as a player module that no pirate base uses."""
    where = XL_RACE_MACRO
    lines = source_lines(xl.data, where)
    edit_name(lines, XL_RACE_MACRO, XL_MACRO, where)
    edit_attributes(lines, b"<identification ", [("makerrace", "player")], where)
    removed = b'<set ref="%s" />' % XL_REMOVED_SET.encode("ascii")
    hits = [i for i, line in enumerate(lines) if line.strip() == removed]
    need(len(hits) == 1, "%s: expected one %s set" % (where, XL_REMOVED_SET))
    del lines[hits[0]]
    return b"\n".join(lines)


# --- Regions ------------------------------------------------------------------

def generate(game_folder, mod):
    """Returns ({path: bytes}, [stale macro paths], [notes], count table)."""
    game = Game(game_folder)
    index = MacroIndex(game)
    required = dependencies(mod)
    total, by_class, extras, ships = build_model(game, index, required)
    xl = XlModule(game, index, required)
    vectors = RawVectors(game)

    wares = ships_region(ships, vectors)
    index_entries = index_lines(ships)
    icons = icon_lines(ships, xl)
    project = project_lines(ships)
    filters = filter_lines(ships)
    lists, list_values = list_lines(ships)
    texts = text_lines(ships)

    regions = [
        (mod / "libraries" / "wares.xml", True, [
            ("buildmodule", xl_ware_lines(xl, vectors)), ("ships", wares)]),
        (mod / "index" / "macros.xml", True, [("index", index_entries)]),
        (mod / "libraries" / "icons.xml", True, [("icons", icons)]),
        (mod / "VS_PlayerShipyard.vcxproj", True, [("macros", project)]),
        (mod / "VS_PlayerShipyard.vcxproj.filters", True, [("macros", filters)]),
        (mod / "md" / "playershipyard_mk2.xml", True, [("lists", lists)]),
        # The text file is kept out of the published repository; without it the
        # other files are still generated.
        (mod / "t" / "0001.xml", False, [("texts", texts)]),
    ]
    output, notes = apply_regions(mod, regions, TASK, SCRIPT)

    written = set()

    def add(folder, name, data):
        path = mod.joinpath(*folder) / (name + ".xml")
        need(path not in written, "macro %s is generated twice" % name)
        output[path] = data
        written.add(path)

    add(XL_FOLDER, XL_MACRO, xl_macro_bytes(xl))
    for ship in ships:
        add(ship.folder, ship.new_macro, ship_macro_bytes(ship))
        if ship.storage:
            add(ship.folder, ship.new_storage, storage_macro_bytes(ship))
    need(len(written) == len(new_macros(ships)), "macro files and index entries differ")

    stale = []
    units = mod.joinpath(*UNITS_FOLDER)
    if units.is_dir():
        stale = sorted((p for p in units.glob("size_*/macros/*")
                        if OWN_MACRO_NAME.fullmatch(p.name) and p.is_file()
                        and p not in written), key=lambda p: p.as_posix())

    storages = sum(1 for ship in ships if ship.storage)
    table = [
        ("Ship wares of the game", total),
        ("Candidates", sum(by_class.values())),
        ("  by class", ", ".join("%s %d" % (cls[len("ship_"):].upper(), count)
                                 for cls, count in by_class.items())),
        ("Scope", SCOPE),
        ("Extra ships", extras),
        ("Mk2 ship wares", len(ships)),
        ("  by class", ", ".join("%s %d" % (cls[len("ship_"):].upper(),
                                            sum(1 for ship in ships if ship.cls == cls))
                                 for cls in TIER)),
        ("Mk2 ship macros", len(ships)),
        ("Mk2 storage macros", storages),
        ("XL build module macro", 1),
        ("Index entries", len(index_entries)),
        ("Icon entries", len(icons)),
        ("Project items", len(project) // 3),
        ("Filter items", len(filters)),
        ("md lists (entries)", ", ".join("%s %d" % (n, len(v)) for n, v in list_values)),
        ("Texts: ship names", len(texts)),
        ("Stale macro files", len(stale)),
    ]
    return output, stale, notes, table


def main(argv=None):
    return run("Generates the Mk2 ships and the XL build module of VS_PlayerShipyard "
               "from the files of the installed game.", generate, __file__, argv)


if __name__ == "__main__":
    sys.exit(main())
