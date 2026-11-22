"""Shared code of the generators of VS_PlayerShipyard.

Used by gen_production_modules.py (task 009) and gen_mk2_ships.py (task 010):
exact arithmetic, the reader of the game's wares (base game plus the
ego_dlc_* extensions), the expansion of a recipe into raw resources, the
writer of marked regions and the common command line.

Nothing of the game is stored in this module. Standard library only; needs
Python 3.12 or newer.
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

# --- Constants of the mod -----------------------------------------------------

RAW_WARES = ("energycells", "helium", "hydrogen", "ice", "methane", "ore", "silicon")
RAW_PENALTY = Fraction(23, 20)

MARKER_BEGIN = "<!--GENERATED:%s:%s BEGIN (tools\\%s, do not edit)-->"
MARKER_END = "<!--GENERATED:%s:%s END-->"


class GenError(Exception):
    """A rule of the generator does not hold for the game or mod files."""


def need(condition, message):
    if not condition:
        raise GenError(message)


# --- Arithmetic ---------------------------------------------------------------

def hu(value):
    """Rounds a non-negative rational half up to an integer."""
    value = Fraction(value)
    need(value >= 0, "negative amount %s" % value)
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def number(text, where):
    try:
        return Fraction(text)
    except (TypeError, ValueError, ZeroDivisionError):
        raise GenError("%s: '%s' is not a number" % (where, text))


# --- Reading the game ---------------------------------------------------------

WARE_SEL = re.compile(r"(?:/wares/|//)ware\[@id='([^']+)'\]")
IF_METHOD = re.compile(r"/wares/production/method\[@id='([^']+)'\]")


def parse_xml(path):
    try:
        return ET.parse(path).getroot()
    except (OSError, ET.ParseError) as error:
        raise GenError("cannot read %s: %s" % (path.name, error))


class Game:
    """Wares and production methods of the game."""

    def __init__(self, folder):
        base = folder / "libraries" / "wares.xml"
        need(base.is_file(), "no libraries/wares.xml in the --game folder")
        root = parse_xml(base)
        self.folder = folder
        self.methods = {}
        self.wares = {}
        # Ware id -> name of the extension that declares the ware, "" for the
        # base game.
        self.sources = {}
        for method in root.findall("./production/method"):
            self.methods[method.get("id")] = method.get("name")
        for ware in root.findall("ware"):
            self._add_ware(ware, "")

        extensions = folder / "extensions"
        self.dlcs = []
        if extensions.is_dir():
            self.dlcs = sorted((p for p in extensions.glob("ego_dlc_*") if p.is_dir()),
                               key=lambda p: p.name)

        # Methods and new wares of all extensions first, then the productions
        # they add to existing wares, so the result does not depend on the
        # order of the extensions.
        pending = []
        for dlc in self.dlcs:
            path = dlc / "libraries" / "wares.xml"
            if not path.is_file():
                continue
            for node in parse_xml(path):
                sel = node.get("sel", "")
                ware_sel = WARE_SEL.fullmatch(sel)
                plain = node.get("pos") is None and node.get("type") is None
                if node.tag == "add" and sel == "/wares/production" and plain:
                    for method in node.findall("method"):
                        need(method.get("id") not in self.methods,
                             "%s declares method %s again" % (dlc.name, method.get("id")))
                        self.methods[method.get("id")] = method.get("name")
                elif node.tag == "add" and sel == "/wares" and plain:
                    for ware in node.findall("ware"):
                        self._add_ware(ware, dlc.name)
                elif node.tag == "add" and ware_sel and plain:
                    pending.append((dlc.name, node, ware_sel.group(1)))
                else:
                    raise GenError(
                        "extensions/%s/libraries/wares.xml: <%s%s> is not understood; "
                        "this script only reads <add> of wares, methods and ware "
                        "children without pos or type"
                        % (dlc.name, node.tag, attributes(node)))
        for dlc_name, node, ware_id in pending:
            condition = node.get("if")
            if condition is not None:
                method = IF_METHOD.fullmatch(condition)
                need(method, "%s: unknown condition %s" % (dlc_name, condition))
                if method.group(1) not in self.methods:
                    continue
            if ware_id not in self.wares:
                need(node.get("silent") == "1",
                     "%s adds to the unknown ware %s" % (dlc_name, ware_id))
                continue
            for child in node:
                self.wares[ware_id].append(child)

    def _add_ware(self, ware, source):
        need(ware.get("id") not in self.wares,
             "ware %s of %s exists already" % (ware.get("id"), source or "the base game"))
        self.wares[ware.get("id")] = ware
        self.sources[ware.get("id")] = source

    def ware(self, ware_id):
        need(ware_id in self.wares, "unknown ware %s" % ware_id)
        return self.wares[ware_id]

    def productions(self, ware_id):
        result = {}
        for production in self.ware(ware_id).findall("production"):
            method = production.get("method")
            need(method not in result,
                 "ware %s has two productions of method %s" % (ware_id, method))
            result[method] = production
        return result


def primary_of(production, where):
    """[(ware, amount)] of a production's primary inputs, amounts as integers."""
    result = []
    for ware in production.findall("./primary/ware"):
        need(set(ware.attrib) == {"ware", "amount"},
             "%s: unexpected attributes on an input" % where)
        amount = number(ware.get("amount"), where)
        need(amount.denominator == 1 and amount > 0,
             "%s: input amount %s is not a positive integer" % (where, ware.get("amount")))
        result.append((ware.get("ware"), int(amount)))
    return result


class RawVectors:
    """Raw resources needed for one unit of a ware, through 'default' recipes."""

    def __init__(self, game):
        self.game = game
        self.cache = {}
        self.open = set()

    def of(self, ware_id):
        if ware_id in self.cache:
            return self.cache[ware_id]
        if ware_id in RAW_WARES:
            vector = {ware_id: Fraction(1)}
        else:
            need(ware_id not in self.open, "production chain of %s is circular" % ware_id)
            self.open.add(ware_id)
            production = self.game.productions(ware_id).get("default")
            need(production is not None, "ware %s has no default production" % ware_id)
            inputs = primary_of(production, ware_id)
            need(inputs, "ware %s is a raw resource outside %s" % (ware_id, ", ".join(RAW_WARES)))
            amount = number(production.get("amount"), ware_id)
            need(amount > 0, "ware %s: production amount is not positive" % ware_id)
            vector = {}
            for input_id, input_amount in inputs:
                for raw, per_unit in self.of(input_id).items():
                    vector[raw] = vector.get(raw, 0) + input_amount * per_unit / amount
            self.open.discard(ware_id)
        self.cache[ware_id] = vector
        return vector

    def expand(self, inputs):
        """[(raw ware, rounded amount)] of an input list, with the raw penalty."""
        total = {}
        for input_id, amount in inputs:
            for raw, per_unit in self.of(input_id).items():
                total[raw] = total.get(raw, 0) + amount * per_unit
        need(set(total) <= set(RAW_WARES), "raw resource outside the raw set")
        result = [(raw, hu(RAW_PENALTY * total[raw])) for raw in RAW_WARES if raw in total]
        return [(raw, amount) for raw, amount in result if amount > 0]


# --- Writing XML --------------------------------------------------------------

def att(value):
    return (str(value).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def attributes(element, skip=()):
    return "".join(' %s="%s"' % (name, att(value))
                   for name, value in element.attrib.items() if name not in skip)


def primary_lines(indent, inputs):
    lines = [indent + "<primary>"]
    for ware, amount in inputs:
        lines.append('%s\t<ware ware="%s" amount="%d" />' % (indent, att(ware), amount))
    lines.append(indent + "</primary>")
    return lines


# --- Macro files --------------------------------------------------------------

def edit_once(lines, pattern, replacement, what):
    """Applies a regex replacement that must match once, in one line."""
    hits = [i for i, line in enumerate(lines) if re.search(pattern, line)]
    need(len(hits) == 1, "%s: expected one matching line, found %d" % (what, len(hits)))
    lines[hits[0]], count = re.subn(pattern, replacement, lines[hits[0]])
    need(count == 1, "%s: expected one match in the line, found %d" % (what, count))


# --- Regions ------------------------------------------------------------------

def replace_region(text, name, lines, file_name, task, script):
    """Replaces the lines between a marker pair, keeping the file's line ends.

    task is the task number in the markers ("009"), script the file name of
    the generator they name.
    """
    begin, end = MARKER_BEGIN % (task, name, script), MARKER_END % (task, name)
    rows = text.splitlines(keepends=True)
    starts = [i for i, row in enumerate(rows) if begin in row]
    stops = [i for i, row in enumerate(rows) if end in row]
    need(len(starts) == 1 and len(stops) == 1 and starts[0] < stops[0],
         "%s: region %s needs exactly one BEGIN and one END marker, in that order"
         % (file_name, name))
    newline = "\r\n" if rows[starts[0]].endswith("\r\n") else "\n"
    body = [line + newline for line in lines]
    return "".join(rows[:starts[0] + 1] + body + rows[stops[0]:])


def apply_regions(mod, regions, task, script):
    """Fills the regions of the mod's files; returns ({path: bytes}, [notes]).

    regions is a list of (path, required, [(region name, lines)]). A file that
    is not required and does not exist is skipped with a note.
    """
    output = {}
    notes = []
    for path, required, parts in regions:
        shown = path.relative_to(mod).as_posix()
        if not path.is_file():
            need(not required, "missing file %s" % shown)
            notes.append("NOTE: %s does not exist; region '%s' (%d lines) was not generated"
                         % (shown, parts[0][0], len(parts[0][1])))
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError as error:
            raise GenError("%s is not UTF-8: %s" % (shown, error))
        for name, lines in parts:
            text = replace_region(text, name, lines, shown, task, script)
        output[path] = text.encode("utf-8")
    return output, notes


# --- Command line -------------------------------------------------------------

def run(description, generate, script_file, argv=None):
    """Command line of a generator: writes or, with --check, compares.

    generate(game folder, mod folder) returns ({path: bytes}, [stale paths],
    [notes], count table). Returns the exit code: 0, 1 when --check finds a
    difference, 2 on an error.
    """
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--game", required=True, type=Path,
                        help="folder of the unpacked game files (holds libraries/wares.xml)")
    parser.add_argument("--check", action="store_true",
                        help="write nothing; exit with 1 when the files are not up to date")
    arguments = parser.parse_args(argv)
    mod = Path(script_file).resolve().parent.parent

    try:
        need(arguments.game.is_dir(), "the --game folder does not exist")
        output, stale, notes, table = generate(arguments.game, mod)
        changed = [path for path, data in output.items()
                   if not path.is_file() or path.read_bytes() != data]
        if not arguments.check:
            for path in changed:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(output[path])
            for path in stale:
                path.unlink()
    except GenError as error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 2
    except OSError as error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 2

    width = max(len(label) for label, _ in table)
    for label, value in table:
        print("%s  %s" % (label.ljust(width), value))
    for note in notes:
        print(note)
    for path in changed:
        print("%s: %s" % ("differs" if arguments.check else "written",
                          path.relative_to(mod).as_posix()))
    for path in stale:
        print("%s: %s" % ("stale" if arguments.check else "deleted",
                          path.relative_to(mod).as_posix()))
    if arguments.check:
        if changed or stale:
            print("CHECK FAILED: %d file(s) differ, %d stale" % (len(changed), len(stale)))
            return 1
        print("CHECK OK: %d file(s) up to date" % len(output))
        return 0
    print("%d file(s) written, %d deleted, %d unchanged"
          % (len(changed), len(stale), len(output) - len(changed)))
    return 0
