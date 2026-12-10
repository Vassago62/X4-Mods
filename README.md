# VS mods for X4: Foundations

These are six small mods for X4: Foundations, made by Vassago62. They add
satellite grids, lockbox and wreck salvage, fleet tools, player-built ships,
patches for some DLC content, and a cheat order for testing.

Each mod is in its own folder. You can enable them all, or only the ones you
want. Two mods need others, as listed below.

## Status

- Checked against the X4 Foundations 9.00 game files.
- Some features are tested in the game. Each section says what is not yet tested.
- The repository holds code only. Some mods are incomplete without local
  game assets. See "What is not in this repository".

## The six mods

Each mod has a source folder in this repository and an installed folder in the
game. The content id is the id the game uses. Dependencies are copied from each
mod's `content.xml`.

| Mod | Source folder | Installed folder | Content id | What it does | Required | Optional |
|---|---|---|---|---|---|---|
| Satellite Grid (version 9) | `VS_SatelliteGrid` | `SatelliteGrid` | `vs_1000000` | Adds a grid order. The ship deploys satellites around the centre of a sector, out to a set radius. Adds the Super Advanced Satellite (mk3), the Ultra Advanced Satellite (mk4, 400 km radar) and the Advanced Resource Probe. The ship restocks its satellites itself, unless you turn "Auto restock" off (see "Satellite Grid restock"). Version 7 adds an automatic grid radius (on by default), a cap on satellites per restock, and a "Continue to next sector" option that moves the ship on when its sector has a complete grid (see "Satellite Grid order options" and "Satellite Grid next sector"). You can change the sector while the order runs. After each pass the ship waits 1 to 2 hours, then checks the grid again: it skips satellites still in place and replaces lost ones. This repeats until you cancel the order. Version 8 adds the "Auto restock" switch (on by default). With it off, the ship never buys satellites. See "Satellite Grid restock". Version 9 fixes "Continue to next sector" for default-behaviour orders, which did not move on in versions 7 and 8 (not yet tested in game). It also shows the "Print debug output" option in grid orders. See "Satellite Grid next sector". | none | none |
| Loot and Salvage (version 6) | `VS_LootAndSalvage` | `LootAndSalvage` | `vs_1000001` | Adds the Lockbox Collector and Abandoned Ship Explorer orders. Changes how fast crews bail out of ships that NPCs and you attack, so ships are easier to capture. Your marines claim ships without flying to them. The claim takes a few seconds. Adds a clean-up script for abandoned ships, mod part and crystal drops, and a salvage counter. The explorer's marine restock can be limited to chosen races. | none | none |
| Fleet Tools | `VS_FleetTools` | `FleetTools` | `vs_1000002` | Adds an Expert auto-trade order and an assist order. Sets how far auto-trade orders reach, from pilot and manager skill. Adds scripts for trade and mining fleets, which name the fleets. Adds more wares to the universal cargo basket, and lets listed container storage carry liquid and solid wares. | none | none |
| Player Shipyard (version 20) | `VS_PlayerShipyard` | `PlayerShipyard` | `vs_1000003` | Adds 11 player-race ships (S, M and L). They use the Terran DLC ship models. Also adds engines, shields, turrets, weapons, M and L station build modules and an XL ship build module. The PLA weapons and turrets have their own PLA names and are listed under the player maker in the equipment screen. On a new game, grants the blueprints for ships, modules, thrusters, turrets and weapons. The custom engines and shields are owned by the player only, so Terran and Pioneer representatives are not expected to sell them. Adds Mk1 to Mk3 shields (S and M) and the Mk1 L shield. Their blueprints are granted, not bought, on a new game and on every load, including old saves. Adds five PLA Mk1 copies of researchable Xenon items: two engines, a small gatling weapon, a medium beam and a medium gatling turret for M ships. Their blueprints are granted with the Xenon research, not on a new game. Adds nanite research, faster Mk2 to Mk4 production modules and raw production modules for the production modules of the base game and the Boron, Split and Terran DLCs. The Nanite-tier engines and shields need that research before they can be built or fitted. Their equipment blueprints arrive with that research, in older saves too. Adds a Mk6 M shield, in both M versions, which needs Nanite Production III. Adds Mk2 versions of 29 combat ships (16 L, 12 XL and 1 M), unlocked by Nanite Production I, II and III. New games only, except the Mk2 ships, the XL ship build module, the S and M Mk1 to Mk3 shields and the L Mk1 shield, the five PLA Mk1 copies and the nanite blueprints, which also work in saves made before this version. | `ego_dlc_terran`, `ego_dlc_split`, `ego_dlc_pirate`, `ego_dlc_boron`, `ego_dlc_timelines` | `ego_dlc_ventures`, `vs_1000000`, `vs_1000004` |
| DLC Patches (version 18) | `VS_DLCPatches` | `DLCPatches` | `vs_1000004` | Patches content from the Split, Pirate, Terran, Boron and Timelines DLCs, and, when the Ventures extension is loaded, the Ventures ships and equipment. Adds liquid and solid cargo to 56 DLC ship hulls, and standard equipment slots on the Erlking. Opens some engines, shields and turrets to the ships of their size, lets the Xenon P fighter and the Xenon miner take the advanced medium shields, lets four newer Xenon S and M ships take ordinary S and M gear (the two corvettes from version 16; the captured B and PE list ordinary gear in game, see "Gear for each ship class"), opens the Terran S and M beam and gatling weapons (Mk1 and Mk2) to the S and M ships that take the Terran lasers, opens the Gamma HEPT plasma gun to the S ships that take them, and gives normal gear to the yacht, the Envoy, the Cypher and the four racers. Lets the Sapporo's engine, L shield, M shield and M turret slots take ordinary L gear, see "Gear for each ship class". Lets the Xenon H (`ship_xen_l_terraformer_01`) take ordinary L and M gear in its engine, shield and turret slots (the H lists ordinary gear in game), see "Gear for each ship class". Lifts the build limit of the five capped Timelines ships (Dart, Xperimental Shuttle, Elite Sport, Theseus Sport and Kestrel Sport), keeps all eight Timelines ships eligible for a Custom Game Start, and makes four Ventures ships buildable when Ventures is loaded. The nine Ventures wares are owned by the player only. The Timelines ships have no owner. Their blueprints come only through normal Timelines play, except the Mk1 racing engine, which DLC Patches grants once the Dart blueprint is owned. Adds production methods and icons, and grants blueprints. See "DLC Patches". | `ego_dlc_split`, `ego_dlc_terran`, `ego_dlc_pirate`, `ego_dlc_boron`, `ego_dlc_timelines` | `ego_dlc_ventures`, `ego_dlc_mini_02`, `vs_1000000` |
| Cheats (version 7) | `VS_Cheats` | `Cheats` | `vs_1000005` | Adds the Cheat Script order and the Spawn Ship order. Each runs once and ends. You start them as a ship's default behaviour. The Cheat Script can run a satellite grid, add blueprints and adjust some achievement stats. Its starting blueprints option now also names the two M Mk6 shields. Sets fixed values and fixed extras on 85 equipment mods. Spawn Ship adds up to 10 player-owned ships next to the ship you fly. See "Cheats". | `vs_1000000` | `vs_1000003` |

Two notes on dependencies:

- Player Shipyard and DLC Patches add production methods to the satellite
  wares. If Satellite Grid is off, the game logs a "no match" line for those
  two changes. This is harmless.
- Cheats can add Terran content even when Terran is not installed. That option
  is off by default.
- The Super Advanced Satellite (mk3), the Ultra Advanced Satellite (mk4) and
  the Advanced Resource Probe have no closed-loop production recipe. With
  Player Shipyard installed, they can be built from raw materials with its
  "Player" build method. The probe does not wear out.

## Satellite Grid order options

These options are set when you give the grid order. Only the sector and
"Auto restock" can be changed while the order runs. The "Auto restock" switch was playtested on 2026-12-09 (see "Satellite Grid restock"). The other options have not yet been tested in game.

1. Automatic grid radius (on by default). The grid radius follows the sector.
   The base size is half the sector core diameter plus 50 km. If a station or
   gate of the sector lies further out, the grid reaches 70 km past it. The
   grid is never smaller than 300 km. The map circle shows the base size, or
   300 km if that is larger. It does not show the extension to a far station or
   gate.
2. Grid radius (if not automatic). Used only when the automatic radius is off.
   Then the grid uses exactly this radius. The range is 200 km to 2000 km, in
   steps of 50 km. The default is 300 km.
3. Auto restock (on by default). When the ship runs out of satellites, it
   buys more at a station. Turn it off and the ship stops instead: it does not
   buy, it stays in its sector, and it waits for you to restock it. See
   "Satellite Grid restock". You can change this while the order runs.
4. Most satellites per restock (0 = no limit). Limits how many satellites one
   restock orders. The range is 0 to 100, in steps of 5. 0 means no limit. The
   free storage and what you can afford still apply. This limit applies only
   when Auto restock is on.
5. Continue to next sector (off by default). Lets the ship move on when its
   sector has a complete grid. See "Satellite Grid next sector".

An order saved with version 6 gets these options with their default values.
An old order that used a 300 km radius turns the automatic radius on. An old
order with any other radius keeps that radius, with the automatic radius off.
An order saved with version 7 or older gets Auto restock on, so it keeps
restocking as before.

## Satellite Grid next sector

When "Continue to next sector" is on, the ship moves on once its sector has a
complete grid. A grid is complete when every slot holds a satellite of the
order's type. The option is off by default.

Version 9 makes this work for orders that are a default behaviour. In versions
7 and 8, a default-behaviour order with a complete grid did not move on, and
no message showed. Version 9 also covers queued orders. Neither has been tested
in game yet (see "Known limitations").

To use it:

1. Give the ship a Satellite Grid order, as its default behaviour or as a
   queued order.
2. Turn on "Continue to next sector" in the order's settings.
3. Wait until the grid is complete. The ship then looks for the next sector,
   as described below.

How the ship picks the next sector:

1. It checks the sectors you know, nearest first by gate distance. The search
   covers sectors up to 100 gate jumps away.
2. It skips a sector when:
   - you do not know it;
   - the ship's travel or activity blacklist covers it. The ship uses the
     blacklist group the game picks for it;
   - it is the current sector;
   - it is on the list of unfinished sectors (see below);
   - a move to it failed earlier in this run.
   Hostile sectors are not skipped unless a blacklist covers them.
3. It takes the first sector that still has empty slots.
4. The ship moves there. The order's sector changes to the new sector, the
   map circle and the name tag follow, and the order restarts there. The
   flight uses the strict blacklist setting. The game can still override a
   blacklist in some cases, for example when no other path exists.
5. When the ship arrives, the logbook shows: "<ship> has finished in <old
   sector> and moves on to <new sector>." Then the "started exploring" and
   "finished exploring" lines show again for the new sector. This is expected.
6. If the game refuses the change, the ship stays in its sector. The logbook
   and the screen show once per order: "<ship> could not change its order to
   <new sector>. It stays in <old sector> and checks again later." The ship
   then waits 1 to 2 hours and checks again. A second refusal in the same order
   shows nothing.
7. If no sector is left, the logbook shows once: "<ship> found no other known
   sector without a complete grid. It checks again later." The ship then waits
   1 to 2 hours and checks again. It shows the message again only after it has
   worked in a sector again.

Unreachable slots:

- If a slot cannot be reached, the ship skips it for this pass and places the
  rest. A sector with a skipped slot still counts as incomplete.
- If five slot moves fail in a row, the pass stops.
- A sector with a skipped slot goes on a list of unfinished sectors. The ship
  does not pick that sector as the next sector. It works there again only when
  you send it there.
- If the only sectors left are on that list, the ship stays where it is. It
  checks again every 1 to 2 hours and shows the "no sector left" message once.

Failed moves:

- If the ship cannot move to the chosen sector, it goes back to its old sector,
  and the order and the name tag go back too. It leaves the failed sector out
  until the ship moves on, goes idle, or a new grid order starts. It waits 15 to
  25 seconds, then tries the next candidate.
- The ship makes at most five failed moves per check cycle. After the fifth, it
  goes idle and waits 1 to 2 hours before it checks again.
- The failure is written only to the debug log. The debug log is written only
  when "Print debug output" is ticked in the order. That option is visible in
  grid orders from version 9 (see "Known limitations").

Your own choice wins:

- If you set another sector while the ship works or moves on, the ship starts
  a new pass in your sector. It does not move on from your sector. The logbook
  shows no 206 for that sector.

Clearing the lists:

- The list of sectors with failed moves is cleared when the ship moves on, when
  it goes idle, and when a new grid order starts.
- The lists left by version 7, which did not tie them to an order, are cleared
  the first time a version 9 grid pass starts on the ship.
- The list of unfinished sectors is cleared when a new grid order starts.
- Cancelling the order does not clear these lists. They stay on the ship until
  the next grid order starts. While no grid order runs, they have no effect.
  See "Messages and lists" under "Satellite Grid restock".

## Satellite Grid restock

A satellite grid uses up satellites as it deploys them. When the ship has none
left, it restocks itself. Restock was playtested on 2026-12-09, with Auto restock on, for a normal restock and for a failed one. Not every case below has been checked in game.

1. The ship looks for the nearest station that you know. The station must not
   be hostile, must be able to build the satellites, and must have the
   resources for at least one.
2. It orders as many satellites as that station can build. The amount is
   limited to the free storage on the ship, to what you can afford and, if you
   set one, to "Most satellites per restock". The logbook shows the amount and
   the price.
3. The order is an Equip order. The ship flies to the station, docks, and waits
   for the satellites to be built. Then the grid order starts again and
   carries on.
4. If the station does not deliver, the ship tries the next nearest station.
   It tries up to 5 stations. If all of them fail, it waits 30 minutes and
   starts the search again.
5. The game shows each restock problem once, not on every retry. The
   messages come back only after the ship has been back in stock and runs out
   again.

Other restock cases:

- If you cannot afford one satellite, the ship waits 10 minutes before it
  tries again.
- If the ship has no free storage for satellites, it waits 30 minutes.
- Stations you own are not charged. Whether the price is charged as shown is
  not yet confirmed in game.

### Auto restock off

"Auto restock" is on by default. With it off, the ship never buys satellites.
The steps above do not apply. The switch-off steps were playtested on 2026-12-09 (P3 to P8).

1. When the ship runs out of satellites, it stops that pass and buys nothing.
   It shows message 208 once. The message is a help message and a logbook
   entry. It reads: "<ship> is out of <satellite> in <sector>. Auto restock is
   off, so it waits for you to restock it and checks again later."
2. The ship stays in its sector. It waits 1 to 2 hours, then checks again.
3. If you give it satellites by hand, the ship places them at the next check.
   That can take up to 2 hours. Changing a setting in the order also restarts
   the pass at once.
4. The ship does not move to another sector while it is empty. This holds
   with "Continue to next sector" on, including after a pass that skipped
   unreachable slots.
5. "Most satellites per restock" has no effect while Auto restock is off.
6. If you turn the switch off during a restock, that restock finishes and is
   paid for. The ship places the satellites it gets, then stops as above.
7. If you turn the switch on again while the ship is empty, the restock starts
   at once.

Known behaviour: with Auto restock off and an empty ship in a sector that
already has a complete grid, message 208 still shows at the next check. No
satellite is bought. This is accepted.

A grid started by the Cheat Script keeps the default setting (on). The switch
has no effect on it.

### Messages and lists

The once-only messages (201 to 204, 208 and 209) and the sector lists belong to
the grid order.

- They are kept when the ship restocks, when a restock interrupts the order,
  and when you change a setting or the sector.
- They are reset when you give a new grid order.
- Cancelling does not reset them. They stay on the ship until the next grid
  order starts, and then they are dropped. If you cancel and give a new order,
  the messages can show again at that point.
- A save made before version 8 keeps its lists until the next new grid order.

## Nanite research and production modules

Player Shipyard adds three research projects. They unlock faster versions of
the game's production modules, raw production modules and Mk2 ships. The same
research also gates the Nanite-tier engines and shields, including the L engines Mk2 and Mk3 and the L shields Mk2 and Mk3.

### The research projects

| Project | Needs first | Unlocks |
|---|---|---|
| Nanite Production I | Nothing. Only the research module of your player headquarters | Mk2 production modules (2 times the speed). Raw production modules. S and M Mk4 engines and shields, the L Mk2 engine, and the L Mk2, Mk3 and Mk4 shields. Mk2 version of the Odachi, a medium combat ship, whose blueprint you own. |
| Nanite Production II | Nanite Production I | Mk3 production modules (4 times the speed). The S Mk5 engine, the Mk5 shields (S, M and L), and the L Mk3 engine. Mk2 versions of the L combat ships whose blueprint you own, including the Sapporo. |
| Nanite Production III | Nanite Production II | Mk4 production modules (8 times the speed). Mk6 shields (S, M and L). Mk2 versions of the XL combat ships whose blueprint you own. |

- The S and M Mk1 to Mk3 shields and the L Mk1 shield need no research and are
  granted from the start. The L Mk2 and Mk3 shields need Nanite Production I. Their
  blueprints are granted with it, and they can be built and fitted only when it is done.
- Each project is done at the research module of your player headquarters,
  as in vanilla. The headquarters must be unlocked first.
- Nanite Production II and III also need the Terran computronic substrate.
  III also needs silicon carbide. Both wares must be delivered to the
  headquarters.
- The three projects can be selected in custom game starts. Selecting a higher
  tier also selects the lower ones.
- The three projects have their own row in the research tree. The row is under
  the station module researches. It is shown in the Research menu and on the
  research page of Custom Game Start.
- Nanite Production I does not need the vanilla Production Module research
  ("Production Module Hack"). That research lets you steal production module
  blueprints from data leaks. It is no longer part of the nanite chain.
- Existing saves: completed nanite research should stay completed, and research
  in progress should continue. The game stores research by project. Expected
  from the files. Not yet tested in game.

### Faster production modules

Player Shipyard adds Mk2, Mk3 and Mk4 versions of every production module of
the base game and the Boron, Split and Terran DLCs. That is 60 modules.
Recyclers are not included.

| Version | Speed | Build cost, compared with the standard module |
|---|---|---|
| Mk2 | 2 times | 2.2 times |
| Mk3 | 4 times | 4.4 times |
| Mk4 | 8 times | 8.8 times |

- Each version keeps the model, maker race and name of the module it copies,
  with Mk2, Mk3 or Mk4 added. For example, "Hull Part Production Mk2".
- Each version uses the same inputs per cycle as the standard module. The
  cycle is shorter. A Mk2 hull part module makes 294 hull parts in 450 seconds.
  The standard module takes 900 seconds.
- Where a product has a race recipe, the faster version keeps it. The Teladi
  hull part module uses teladianium, as in vanilla. The medical supply modules
  keep their race variants. The Terran energy cell module keeps its Terran
  recipe.
- You receive a version when its tier is researched, for each module whose
  normal blueprint you own. You also receive it later, when you get that
  blueprint.
- The marks of the nanite modules are separate from the marks of the
  equipment. A Mk4 nanite module needs Nanite Production III. A Mk4 engine
  needs Nanite Production I.

What gates these modules is their blueprint. You receive a version when its
tier is researched and you own the blueprint of the standard module. According
to the game files, the vanilla Production Module research does not gate
building them. Not yet tested in game.

### Raw production modules

A raw production module makes its product directly from raw resources. It skips
the intermediate wares. The raw resources are energy cells, helium, hydrogen,
ice, methane, ore and silicon.

- The raw module is named after its product, with "Raw" added. For example,
  "Hull Part Production Raw".
- It uses 15% more raw material than the standard chain. The cycle time and
  output are the same as the standard module.
- For example, the hull part raw module uses 460 energy cells, 153 methane and
  878 ore per 900 seconds. It makes 294 hull parts.
- It costs 2.2 times the standard module to build, the same as a Mk2 module.
  There are no faster raw versions.
- You receive it with Nanite Production I, for each normal blueprint you own.
- 47 of the 60 modules have a raw version. None is made for these 13 modules,
  because their recipe already uses only raw resources: energy cells (general
  and Terran), graphene, refined metals, silicon wafers, superfluid coolant,
  water, antimatter cells, teladianium, computronic substrate, metallic
  microlattice, protein paste and stimulants.

### Raw build recipes

Production modules can also be built from raw resources. Choose the "Player"
build method for the module.

- This recipe is on 56 production modules of the game that had none. The four
  that already had one keep theirs. Recyclers are not included.
- Every new Mk2, Mk3, Mk4 and raw module has one too.
- The Boron production modules need ice for their raw build recipe.
- The raw build recipe uses 15% more raw material than the standard recipe.

### Equipment gate

- The 20 Nanite-tier items are the S and M engines and shields from Mk4 on, the L
  Mk2 and Mk3 engines, and the L Mk2 to Mk6 shields. Their blueprints come with the
  matching research, also in existing saves. Terran and Pioneer representatives are
  not expected to sell them.
- Until the matching project is done, these items cannot be built or fitted.
- Nanite Production I gates the Mk4 engines (S combat, M combat and M travel),
  the Mk4 shields (S, M01, M02 and L), the L Mk2 and Mk3 shields, and the L Mk2 engine.
- Nanite Production II gates the Mk5 engines and shields and the L Mk3 engine.
- Nanite Production III gates the Mk6 shields (S, M and L).
- The S and M Mk1 to Mk3 shields and the L Mk1 shield are not gated.
- The two PLA Mk1 engines copied from Xenon are not gated. They sit outside the
  Mk4 to Mk6 engine line, and their blueprints come from the Xenon research.
- Items already fitted are not affected.
- The 20 items are owned by the player only. Terran and Pioneer representatives
  and NPC ships are expected not to have them. NPC ships that already carry them
  keep them. This follows from the owner setting. Not yet confirmed in game.

### Mk2 ships

Player Shipyard adds Mk2 versions of 29 combat ships: 16 L ships, 12 XL ships
and 1 M ship, the Odachi. They come from the base game and the Boron, Split,
Terran, Pirate and Timelines DLCs. Each Mk2 ship has the name of its ship with
"Mk2" added, for example "Behemoth Vanguard Mk2". Small ships, traders and
miners have no Mk2 version in this release. The Odachi is the only medium ship
that has one.

Two of the 29 ships, the Sapporo and the Odachi, come from the Timelines DLC.
The base game gives them no owner, so the Mk2 script adds them to every scope
setting by name. From version 13, DLC Patches no longer changes their owner.
They have no owner, as in the game. Their blueprints come only through normal
Timelines play.

- Hull, top speed, boost, travel and reverse speed, acceleration, strafing and
  turning are estimated at about 15% better than the standard ship. The
  estimate comes from the game's ship values. It is not yet measured in game.
- Slots, weapons, crew, hangars and cargo are the same as the standard ship.
- The price is 1.5 times the price of the standard ship.
- The standard build recipe uses 1.15 times the materials. The "Player" build
  recipe is made from raw resources, and it uses 15% more raw material again.
- The build recipes have no research. The research gates only the blueprint.
  This lets you order more than one Mk2 ship at a time. Not yet tested in game.

How you get the blueprint:

- You get a Mk2 blueprint when you own the blueprint of the standard ship and
  have researched Nanite Production I (for the Odachi), Nanite Production II
  (for L ships) or Nanite Production III (for XL ships).
- If you get the standard blueprint after the research, the Mk2 blueprint is
  granted at once.
- The grant also runs when you load a game. Saves made before this version get
  the Mk2 blueprints they already qualify for.
- As far as the game files show, NPC factions do not build or sell Mk2 ships,
  and Mk2 ships are not available in custom game starts. Not yet confirmed in
  game.

The XL ship build module:

- Player Shipyard adds an XL ship build module with the Terran look. You are
  given its blueprint free when the game starts and when you load a game.
- The module has a standard recipe, a Terran recipe and a "Player" recipe made
  from raw resources.

Nothing in this section is tested in game yet. The open points are listed in
"Known limitations".

## Fleet Tools trade range and fleets

### Trade range

An auto-trade order has a range. The range is how many jumps a ship may go
from its home sector to find a trade. The game shows skill as stars, from 0
to 5. The range uses the better of two skills: the pilot's piloting skill and
the trade manager's management skill.

Range in jumps = stars x multiplier. The multipliers are 1 for Basic, 2 for
Advanced and 4 for Expert.

| Stars | Basic | Advanced | Expert |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 4 |
| 2 | 2 | 4 | 8 |
| 3 | 3 | 6 | 12 |
| 4 | 4 | 8 | 16 |
| 5 | 5 | 10 | 20 |

- Under 1 star, the ship stays in its home sector.
- Basic has no range setting. It always uses its maximum range. A Basic ship
  with 1 star or more now leaves its sector. Before this change, Basic ships
  always stayed in their sector.
- Advanced and Expert have a range slider. The slider goes up to the maximum
  in the table. A new order starts at the maximum.
- Orders saved before this change keep the range they store. This applies to
  Advanced and Expert orders. The new maximum applies once you move the slider.
- Station-assigned traders keep the vanilla range. That is the number of
  stars, with no multiplier.
- An assisting ship uses the range of the trade order at the top of the chain.
  Its own skill sets the stars. For example, a 2-star assistant under an
  Expert commander can trade up to 8 jumps away.
- Expert needs a pilot with 4 stars. It is not offered for spacesuits.
- Expert at 4 or 5 stars is meant to reach the whole map. This is an estimate
  from the map layout. It is not yet tested in game.

### Fleet names

The trade and mining fleet scripts name each fleet from its order. The script
renames the fleet when the order or its wares change.

- A name you give a fleet is never overwritten.
- A fleet with an empty name is named again by the script. To hand a fleet back
  to the script, clear its name.
- A fleet named by an older version of this mod keeps the script name only if
  the name matches the old text exactly. Any other name counts as yours.

### Universal cargo

- The universal cargo basket lists more wares, including ore and gas. Traders
  in the basket can buy and sell these mined wares. A mining hub can therefore
  ship its output to other traders.
- Three more base-game hulls can carry liquid and solid wares: the Argon XL
  carrier, the Teladi L container and the tugboat.
- NPC traders that use the same basket are affected too. For example, an NPC
  refinery's traders can buy ore from a player hub. This is intended.
- DLC Patches makes the same change to the DLC hulls. That mod needs the DLCs
  it patches.
- This change does not make traders load fuller. Cargo use is planned as a
  separate task.

### Debug output

Debug output is off by default. The fleet scripts write debug files only when
it is switched on.

1. Open `md\FleetTools_Debug.xml` in the mod folder. In your game, this is
   `extensions\FleetTools\md\`. In this repository, it is
   `VS_FleetTools\md\`.
2. Change `exact="0"` to `exact="100"`.
3. Start X4 with the `-scriptlogfiles` option. Without it, no files are written.
4. Start a game or load a save. The switch is applied on each start and load.
5. When you are done, set the value back to `0`.

The trade order also has its own "Print debug output" option. That option is
separate from this switch.

### Trade log

The trade log writes one line for each completed trade of your own ships on
AutoTrade (Local, Advanced and Expert). It covers the ships that trade for
you, the ships that assist them, and your station traders.

Not logged:

- Miners.
- The trade-for-station (Middleman) order.
- Plunder, restock and salvage.
- A single manual trade order on a ship without AutoTrade.
- NPC ships.
- Ware and crew exchanges.

To switch the log on, start X4 with the `-scriptlogfiles` option. Without this
option, nothing is written. The log does not use the switch in "Debug output".

The file is `trade_log.csv`. It is in a `FleetTools` folder, inside the `logs`
folder of your X4 user folder under Documents.

- The file has no header line. Fields are separated by `;`.
- A `;` in a ship or station name is written as `,`. Quote marks, line breaks
  and a leading `=`, `+`, `-` or `@` are written unchanged. Such a name can
  upset a spreadsheet that opens the file.
- Ship and station names are written as you typed them. Check the file before
  you share it.
- Each trade adds a line at the end of the file. Lines are kept across game
  sessions. The mod never clears the file. Delete or rename it between
  measurements.
- Each line has 20 fields, in the order of the table below.

| No. | Name | Meaning |
|---|---|---|
| 1 | build | The mod build that wrote the line. `FT3` is Fleet Tools 3. |
| 2 | time | Game time of the trade. |
| 3 | ship | Name of the ship. |
| 4 | ship_id | ID code of the ship. |
| 5 | size | `S` (also for anything smaller), `M`, `L` or `XL`. |
| 6 | hold | Cargo capacity of the ship, all storage types, in cubic metres. |
| 7 | order | ID of the AutoTrade order, such as `TradeRoutine_Expert`. For kind `assist`, it is the AutoTrade order of the commander that the ship assists. |
| 8 | kind | `free` for a ship with no commander, or with a ship as commander, when it does not assist. `station` if the commander is a station. `assist` for a ship that assists an AutoTrade commander. |
| 9 | commander | ID code of the station or ship that commands this ship. Empty if there is none. |
| 10 | dir | `buy` if the ship buys the ware, `sell` if it sells. |
| 11 | ware | ID of the ware. |
| 12 | amount | Number of units that were moved. |
| 13 | ware_vol | Volume of one unit of the ware, in cubic metres. |
| 14 | fill_pct | Amount as a percentage of the hold that can carry this ware. Whole number. |
| 15 | unit_price | Price of one unit, as the game gives it. |
| 16 | buyfree | `1` if the game marks the trade as free for the buyer, otherwise `0`. |
| 17 | partner_id | ID code of the trade partner. |
| 18 | partner | Name of the trade partner. `;` is written as `,`. |
| 19 | partner_owner | Faction ID of the partner's owner, such as `player` or `argon`. |
| 20 | minload | Minimum load of the order. Always empty in Fleet Tools 3. |

The printed format of time, hold, unit price and partner owner has not been
checked in game yet.

Known limits:

- A trade order that is added to a ship already on AutoTrade, by you or by a
  mission, is logged as an AutoTrade trade.
- An AutoTrade order that is queued, instead of being the ship's default
  order, is not logged.
- Fill % uses only the part of the hold that can carry the ware. It is not a
  share of the whole hold.
- Not yet tested in game.

### Compatibility and removal

- Fleet Tools patches these vanilla scripts: `order.trade.routine`,
  `order.trade.routine.advanced`, `order.assist`, `order.trade.perform` and
  `move.undock`. It also patches `aicompat`, the game's list of AI script
  versions. It changes the cargo settings of three storage hulls.
- Another mod that patches the same lines can conflict with this mod.
- After you remove the mod, Basic traders keep the range they were given. They
  keep it until you reissue the order.

## Loot and Salvage capture and collectors

This part covers how ships are captured, the two collector orders, the drops
and the debug output. The rules come from the mod's own files. The numbers are
estimates from the formulas. None of this has been tested in the game yet.

### Ships that NPCs own

When a ship is attacked, its crew can bail out. When the last crew member
leaves, the pilot can bail out too. The ship is then ownerless. You can claim
it, or your marines can board it.

- A check happens every 5 to 10 seconds while the ship is under attack.
- Each check has a chance that crew bail out. The chance is about 18 to 79 %.
  Crew skill, pilot morale, attacker skill, hull size and the state of the
  battle move it up or down.
- When crew bail out, about 14 to 60 % of the crew leave. The base is 35 %, and
  the same factors scale it. At least one crew member leaves.
- Capital ships have no extra penalty. Their pilots bail out once the crew are
  gone.
- A pilot who stays may lose morale.
- Attacks by you or your fleet run at the full rate. Attacks by NPCs run at
  about a quarter of the rate. Fights between NPCs leave fewer ownerless ships,
  but some still happen.
- Xenon ships are still harder to capture. They bail out at a lower rate.

### Your own ships

Your own ships keep the base game's rules. The chance, the crew per check, the
gap between checks and the morale effect are the same as in the base game.
Crew of your own ships leave in spacesuits.

### Protections

These are the same as in the base game:

- Pilots that the game marks as story characters are not scuttled.
- Mandatory turrets and shields are never destroyed.

### Hailing and claiming

- You can hail a ship and ask it to surrender. Large ships can surrender too,
  not only small and medium ones.
- The option appears when the ship has no shield or its shield is below 20 %,
  and its hull is below 75 %.
- Your marines do not fly a boarding pod to an abandoned ship, and they do not
  attach to it. The claim takes a few seconds. "Near you" and "far away" follow
  the game's attention level for the marine's ship, not strictly the distance.
  For a ship near you, the marine waits about 1 second, claims the ship, and then
  needs about 2 seconds more, so the whole claim takes about 3 seconds. For a
  ship far away, the marine waits 1 to 3 seconds before the claim and 1 to 3
  seconds after it, so the whole claim takes 2 to 6 seconds. A message says that
  the ship has been claimed.
- The claim runs once. The boarding pod is removed after the claim. This also
  happens when the marine joins the crew, when the marine is taken prisoner, and
  when the target is lost. If the marine is still in the pod, it is lost with the
  pod.
- If the target is gone before the claim starts, the boarding pod is removed, and
  the marine is lost with it.
- If the claim script is cut off after the claim, the mod tries to complete the
  claim. This is not yet tested. It does so only when the marine is then the
  target's pilot. The hull and equipment damage to the claimed ship, the
  ships-claimed statistic, the marine's experience and the claim message are
  skipped. The boarding pod is removed.
- If the claim script is cut off before the claim, the boarding pod and the marine
  are lost, and the ship stays ownerless.
- NPC marines still fly a boarding pod to the ship and attach. They show no
  message.

### Clean-up

A ship that a crew left behind is removed if nobody claims it. After 60
minutes, the clean-up checks every 10 minutes. Each check has a 25 % chance to
destroy the ship.

### Lockbox Collector

The Lockbox Collector is an order for a ship. It flies to lockboxes in one
sector, opens them and collects the drops.

- It collects ordinary lockboxes of every rarity. It also collects special
  crates that appear in normal sectors.
- It skips story, research, trap and mission crates. These stay where they are.
- If a sector has no lockbox type, the ship waits 1 to 2 minutes between looks.
- If the sector is invalid or cannot be reached, the order ends. Its name is
  restored. A standing (default) order is cancelled too, so it does not start
  again.
- A lockbox it cannot reach is skipped. It is tried again at most every 5
  minutes.
- "Deposit to HQ" sends the cargo to your headquarters when the pilot's
  inventory is above the "Deposit threshold".
- When your own ship opens lockboxes near you, the same skip rules apply.

### Abandoned Ship Explorer

The Abandoned Ship Explorer is an order for a ship with marines. It looks for
ownerless ships and sends its marines to claim them.

- Marines come first. Any marine counts, whatever its skill tier. Without
  marines, the ship only waits. If "Show Messages?" is on, it shows one message
  about this. Adding marines makes it start again. The restock option below can
  add them for you.
- Before it picks a target, it looks for a free launch slot for boarding pods.
  If there is none, it writes a debug line and carries on. When a claim starts
  and no slot is free, it shows one message. It does not repeat the message
  until a slot is free again.
- It looks only at sectors that you know, and only at sectors it can reach
  through known gates.
- It skips ships that have a pilot or crew, ships that are docked, and ships
  that cannot be captured.
- It picks the nearest ship by number of gates, then by distance.
- It sends a marine in a boarding pod. After the pod launches, it waits up to 2
  minutes for the owner to change.
- If it cannot reach a ship, or has no free pod slot, it skips that ship until
  its next wait.
- Its anchor is the position set in the order. Without one, it uses its job
  sector, its commander's sector or its own sector.
- Between searches it waits the time set in "How long to wait?". The default
  is 60 seconds.

#### Marine restock

Restock is off by default. Turn on "Restock marines?" in the order to use it.
It is not yet tested in game.

Restock starts only when all of these are true:

- The ship has no marines. Restock does not top up a few marines.
- The ship belongs to you.
- The ship has free space for crew.

The explorer then looks for a station, in this order:

1. Your own stations first. They cost nothing. Their marines come from the
   station's workforce, which can lower that station's production.
2. Then other known stations that are not hostile. The station must have a ship
   trader, as shipyards, wharfs and equipment docks do. It must be able to equip
   and supply this ship's class, and have crew. For a small or medium ship, the
   station must allow docking. The station must also be reachable. The nearest
   comes first: fewest gates, then distance.

The number of marines is the smallest of these:

- the free space for crew on the ship,
- "Max marines" (default 10, from 1 to 50),
- the free crew at the station (of the accepted races, when some races are off),
- what "Max price per restock" allows,
- your money.

Own stations are free. Other stations cost an estimated 5,000 to 10,000 Cr per
marine, at a normal price factor. A station with more free crew gives a lower
estimate. A station's build price factor scales the estimate. The estimate does
not use menu discounts. Set "Max price per restock" to 0 to never buy from other
factions. Own stations are still used.

##### Accepted races

The order has six options, one for each race. They are normal rows in the order dialog, under "Max price per restock". They apply only when "Restock marines?" is on. The six rows are: "Accept Argon marines?",
"Accept Boron marines?", "Accept Paranid marines?", "Accept Split marines?",
"Accept Teladi marines?" and "Accept Terran marines?". All six are on by
default.

- All six on, or all six off: the explorer buys marines of any race, as before.
- Some on and some off: the explorer buys only marines of the races that are
  on. This applies to your own stations too.
- A station with no crew of an accepted race is skipped. Race-free crew, and
  crew of a race you turned off, do not count.
- The order fills from the accepted race with the most crew at that station.
  When that race runs out, it takes the next race.
- The amount and the price count the crew of the accepted races only.
- The game may refuse an order that has more than one race. Then the explorer
  retries once at the same station, with the single race that has the most crew.
  The retry buys at most what that race has. Its price uses the average price of
  the accepted races, so it is never higher than the first price. If the retry
  is refused too, the usual rules for a refused order apply.
- The script does not check the races of the marines that the game delivers.
  See "Known limitations".

The explorer orders the marines as a build at that station. The ship's Equip
order then runs. The ship flies to the station, docks and waits while the
marines are added. The game charges once, when the build starts. It refunds any
marine it could not add. The mod never moves money itself.

When the build is done, the explorer starts again and carries on with its search.

If something goes wrong:

- A station that does not accept the order is skipped. The explorer tries the
  next one. After 5 stations fail, it waits for the "How long to wait?" time,
  then starts the search again with a fresh list.
- If the Equip order has not taken over the ship within 10 seconds, the restock
  is removed. No money is taken.
- A station that takes at least half the cost, or gives money back, without
  sending marines is skipped until marines are on board. If at least half the
  cost was taken, restocking also stops for this order. The stop lasts until
  the order ends or a new explorer order starts.
- A station that takes less than half the cost without sending marines is
  skipped until marines come aboard, or until the explorer finds no station and
  waits.
- If a refit is still running when the explorer runs again, it waits up to 30
  minutes from the order. Then it cancels the refit. If the game cannot cancel
  it, the explorer tries again up to 5 times, 30 seconds apart. After that it
  stops restocking for this order.
- While the Equip order runs, the explorer does not act. So a refit that never
  ends keeps the ship docked. To move on, cancel the ship's Equip order in the
  order list. The explorer then removes the restock.

The restock uses these messages. They need "Show Messages?" to be on.

- 111: a restock is ordered. It gives the amount, the station and the price.
- 112: no station can supply marines. The explorer waits and tries again.
- 113: the ship cannot pay for any marine within "Max price per restock" and
  your money. The explorer waits and tries again.
- 118: money was taken, but no marines arrived. Restock is stopped for this
  order.
- 125: no station has marines of the accepted races. It shows in place of 112
  when some races are off, and only then. It shows once, like 112. The explorer
  waits and tries again. It can also show when no station can be used for
  another reason: no reachable station, all stations skipped, or "Max price per
  restock" set to 0 with no own station that has crew of the accepted races.

Messages 111 to 113 show once until marines are on board. Message 118 shows
once per order. Message 108 does not show straight after 118.

With "Print debug output" on (not reachable in the release game, see "Known limitations"), the restock writes each step to the "Abandoned
Ship Explorer" log. The log shows the marines and the money before and after
each restock.

When some races are off, the log also shows the accepted races, the crew of each
accepted race at each station, the races the explorer orders, and the races of
the marines on board after each restock.

### Drops

- Where X4 9.00 already drops rare mod parts, the 9.00 chances and contents
  apply. Each drop is rolled once.
- The mod also adds rare mod parts to small pirate ships (10 % chance), small
  civilian ships (10 %) and medium civilian ships (20 %).
- Magnetic material and unstable crystals drop from lockboxes. Common lockboxes
  give a small chance. Unusual and rare lockboxes give more, with larger
  amounts.

### Salvage counter

The objects recycled statistic goes up only when your own ships deliver scrap
successfully.

### Debug output

Loot and Salvage writes its md debug output only when it is switched on.

1. Open `md\LootAndSalvage_Debug.xml` in the mod folder. In your game, this is
   `extensions\LootAndSalvage\md\`. In this repository, it is
   `VS_LootAndSalvage\md\`.
2. Change `exact="0"` to `exact="100"`.
3. Start X4 with the `-scriptlogfiles` option. Without it, no files are written.
4. Start a game or load a save. The switch is applied on each start and load.
5. When you are done, set the value back to `0`.

The switch covers three folders. `loot_and_salvage` holds the bail checks, the
hail checks and the claim trace. `lockbox_collector` holds the output of your
own lockbox opening. `AbandonedShipCleanup` holds the clean-up output.

The Lockbox Collector and the Abandoned Ship Explorer each have their own
"Print debug output" option. It is off by default. The Lockbox Collector writes
to `lockbox_collector`, and the explorer writes to `Abandoned Ship Explorer`.

#### Claim trace

The claim trace writes to a file named `claim` in the `loot_and_salvage` folder.
It is off by default. It is written only while the switch is 100 and the game
was started with `-scriptlogfiles`. It is for testing the claim fix.

- Each step of a marine claim writes one line. Only the line for the move shows
  the time, the marine, its ship, its boarding pod, the target, the owner of the
  target and the ship the marine controls. The other lines show part of this.
- Fifteen seconds after a player marine starts a claim, one more line shows the
  state of the target, its pilot and the player's boarding pods.
- If a claim script is cut off, one line says so. It shows whether the claim had
  run, whether it had finished, and whether the boarding pod still existed.

The name of the file and the lines may change before the fix is confirmed.

### Saves

- Running orders keep working. The order ids, names and settings did not
  change.
- Both orders have an upgrade step for saves made before this version.
- Orders saved before Loot and Salvage 6 accept every race after the update.
  Their six race options are on.
- A save made during a marine claim may resume at a different step. This is not
  yet tested in game. Expected from the code:
  - A save made after the ship has become yours does not claim it again.
  - A save made before the claim usually claims once, as normal.
  - A save made while the marine waits to clean up keeps its boarding pod until
    the ship's attention changes. The old version waited for that change.
- A save made in the middle of a scrap delivery may resume at a different step.
  This is not yet tested.

### Compatibility

Another mod that changes the same lines of these scripts can conflict with this
mod. Marine restock uses the game's ship trader and Equip order. Another mod that
changes those can conflict with it.

## DLC Patches

DLC Patches is version 18. It changes parts of the Split, Pirate, Terran, Boron
and Timelines DLCs, so those DLCs must be installed.

Version 18 adds a Terran production method for the Ultra Advanced Satellite
(mk4). It is not yet tested in game.

The Envoy Pack (`ego_dlc_mini_02`) is optional. Its patches are expected to do
nothing without it. Not yet tested in game.

The Ventures extension is optional. The game loads it only when its online
validation succeeds, so it can be installed and still not be loaded. The game
validates the Ventures extension through its online settings. Check the
Extensions menu to see whether Ventures is listed as loaded. Without it, the
Ventures part of this mod adds nothing, and the rest of DLC Patches still loads.

Without the Ventures extension loaded, the rest of DLC Patches and of Player
Shipyard is expected to work. That covers the cargo patches, the Erlking slots,
the Pirate gatling turret blueprint, and the rest of Player Shipyard. There are
no Yasur ships, no Ventures equipment, no Ventures blueprints and no "Player"
recipes for those wares. This is expected from the files. It is not yet tested
in game.

The Yasur ships, the Ventures equipment, their blueprints and their "Player"
recipes need the extension loaded. Loading a save that has Yasur ships built
through this mod, without Ventures loaded, is not yet tested.

### What it changes

- Cargo: 56 DLC ship hulls take liquid and solid cargo, as well as containers.
  The yacht also takes condensate. 27 of these 56 were added in version 2 of
  this mod.
- Player Shipyard Mk2 ships that use the same cargo modules as a patched hull
  also take liquid and solid cargo.
- Erlking (the Pirate XL battleship):
  - Its medium and large turret slots take standard gun turrets from the base
    game and the DLCs, as well as its own. They do not take missile turrets.
  - Its six missile slots take standard gun turrets and standard missile
    turrets, as well as its own.
  - Its shield and engine slots take standard XL shields and engines, as well as
    its own.
- Yacht (Astrid):
  - Its engine, shield and turret slots take the yacht's own parts, and also
    the normal gear of their size. See "Gear for each ship class".
  - Its turret slots take the yacht turret and the Pirate battleship gatling
    turret. The second turret slot now takes the yacht turret, like the other
    five.
  - Its two weapon slots still take only the yacht's own weapon. Normal medium
    weapons do not fit them. The yacht has custom weapon animations, so standard
    weapon models may not sit right in its hatches. Whether they can be made to
    fit is for the test in "Yacht weapon test".

### Gear for each ship class

Version 7 changes the tags of some engines, shields, turrets and ship slots,
and the ware tags of the yacht and the four racers. It also grants one more
racing engine blueprint and adds the Envoy Pack as an optional dependency. It
changes no stats, prices or models. The changes let the normal gear of a class
fit more ships. Version 8 also opens the eight Terran S and M beam and gatling
weapons. Version 9 also opens the Gamma HEPT plasma gun to the S ships that
take the Terran lasers. Version 10 also lets the Xenon P fighter and the
Xenon miner take the advanced medium shields. Version 12 also opened the slots
of the four newer Xenon S and M hulls. The heavy fighter works in game, and the
Xenon B did not (user report, 2026-12-02). Its fixed default loadout limited
its gear list. Version 16 adds the tag `allowloadoutoverride` to the B and PE.
In game, the tag lifts that limit: the captured B and PE list ordinary gear
(user playtest, 2026-12-04). Version 15 also lets the
Sapporo take ordinary L gear. Version 17 also lets the Xenon H take ordinary L
and M gear in its engine, shield and turret slots. In game, the H lists ordinary
gear, and fitting, flying, firing, and save and reload pass (user playtest,
2026-12-04). See the bullets below.

- Gear that now fits the ships of its size. Xenon and Khaak ships do not take it,
  except that the Xenon P fighter and the Xenon miner take the Astrid and Envoy
  shields (M), and the four newer Xenon S and M hulls take the ordinary gear
  described in the Xenon bullets below. The Xenon H (version 17) takes ordinary
  L and M gear, see its bullet. The corvettes depend on version 16, see
  there.
  - The Astrid yacht's engine, shield and turret (M). The turret fits the
    medium turret slots that are unhittable. Those are on M ships only, not on
    L or XL ships.
  - The Envoy engines and shield (M).
  - The racing engines and shields (S).
  - The Xperimental shield (S).
  - The eight Terran S and M beam and gatling weapons, Mk1 and Mk2. Each now
    fits every S or M ship weapon slot that takes the Terran lasers. This is
    done by giving the weapons the same slot tags as the lasers. No ship slot
    is changed. Their stats, prices, military licence and Terran ownership are
    unchanged. The mod grants no blueprint for them, so they are obtained as
    before. The Terran S weapons fit the Xenon heavy fighter and the Terran M weapons fit
    the two Xenon corvettes from version 16. The Terran weapons on the corvettes
    are not yet checked in game. The solid miner takes none (see the Xenon bullets
    below). No other Xenon ship and no Khaak ship takes them. The yacht's
    two main weapon
    slots stay closed. Ships with a fixed default loadout, such as drones and
    the Ventures tier ships, list only that loadout, so these weapons do not
    show on them. Until version 16, the two Xenon corvettes were in that group. The
    equipment screen's label on these weapons is expected to
    change to the lasers' label. Not tested in game.
  - The Gamma HEPT plasma gun (`ARG S Gamma HEPT Mk1`), the Xperimental
    shuttle's gun. It fits every S ship weapon slot that takes the Terran
    lasers, on the Xperimental shuttle and on other S ships. This is done by
    giving the gun the same slot tags as the lasers. No ship slot is changed.
    Its stats, price, general-use licence and Terran ownership are unchanged.
    From version 13, DLC Patches no longer grants its blueprint. It comes through
    the game's own Timelines play. It is listed under Argon in the
    equipment screen's race filter, because its maker race is Argon. Its model
    was built for the Xperimental shuttle. How it looks on other hulls is not
    yet checked in game. The Xenon heavy fighter takes it too (see the Xenon bullets below). No other
    Xenon or Khaak ship does. Drones are not
    expected to list it. Fit, model and firing are not yet tested in game.
- Ships that now take normal gear of their class:
  - The Astrid yacht: its engine, shield and turret slots.
  - The Envoy and the Cypher: their engine and shield slots.
  - The four racers (Dart, Elite Sport, Theseus Sport and Kestrel Sport): their
    engine and shield slots.
- Two Xenon ships, the Xenon P fighter (`ship_xen_m_fighter_01`) and the Xenon
  miner (`ship_xen_m_miner_01`), from version 10 of DLC Patches. Each of their
  two medium shield slots now also takes every shield tagged `advanced`. These
  include the Argon, Paranid, Teladi, Split, Terran and Boron medium shields, the
  Player Shipyard M01 shields (Mk1 to Mk6) and the Astrid shield. In all, 25
  more shields fit, by a file simulation. Before, the slots took only the Xenon
  and Khaak medium shields. The other Xenon ships, except the four of
  version 12 and the H of version 17, and the Khaak ships do not
  change. The P fighter and the miner have a fixed default loadout, so the new
  shields are expected not to be listed on them. The version 10 change is then
  not expected to do anything for them. The game files also mark them as not
  capturable, so Loot and Salvage is not expected to capture them. NPC Xenon P
  fighters and miners are not expected to change, because none of the
  new shields belongs to the Xenon faction. This is inferred from the files. Not
  tested in game.
- Four newer Xenon ships, from version 12 of DLC Patches: the heavy fighter
  (`ship_xen_s_heavyfighter_01`), the two corvettes (`ship_xen_m_corvette_01`
  and `ship_xen_m_corvette_02`) and the solid miner
  (`ship_xen_m_miner_solid_01`). Each also takes ordinary gear of its class.
  Its Xenon gear still fits. The heavy fighter works in game (user report,
  2026-12-02). The Xenon B did not take ordinary gear at that time (user
  report, same date). Version 16 added the tag that lifts its fixed default
  loadout limit. In game, the captured B and PE list ordinary gear, and presets
  work on both (user playtest, 2026-12-04). Fitting ordinary gear, saving and
  reloading pass on the B and on the PE. The solid miner also lists ordinary gear
  in game (user playtest, 2026-12-04). Beyond these checks, the sub-bullets below
  are what the files allow, including the solid miner's fit. The special gear that DLC Patches already opened to
  ordinary slots also fits these hulls: the Astrid yacht's engine, shield and
  turret, the Envoy engines and shield, the racing engines and shields, and the
  Xperimental shield.
  - Shields and engines: ordinary S shields and engines on the heavy fighter,
    and ordinary M shields and engines on the corvettes and the miner. Hittable
    shields do not fit.
  - Weapons: ordinary S weapons on the heavy fighter and ordinary M weapons on
    the corvettes. This includes the Terran beam and gatling weapons and the Gamma HEPT plasma
    gun, described above. The Terran S weapons and the Gamma HEPT fit the heavy
    fighter, and the Terran M weapons fit the corvettes. The solid miner takes
    none of them.
  - Turrets: ordinary unhittable M turrets on the two turret slots of
    `ship_xen_m_corvette_02` and on the turret slot of the solid miner.
  - Mining: the solid miner's mining slot takes ordinary mining lasers,
    including the Player Shipyard one. Mining turrets do not fit.
  - Not opened: missile launchers (these hulls have no missile storage),
    mining turrets, hittable shields and turrets, Kha'ak gear, and the five
    older Xenon S and M ships.
  NPC Xenon heavy fighters and solid miners may now be generated with ordinary
  gear. This is accepted, but not yet seen in game. NPC corvettes could show
  ordinary gear from the slots opened in version 12 alone. If they show it
  because of version 16, that tag is removed again (see "Known limitations").
  In game, NPC B and PE ships still carry Xenon gear only (user observation,
  2026-12-04; spawn time not checked). So that undo rule has not been triggered.
  Kha'ak ships are unchanged.
  The rest of the fit is inferred from the files with a fit simulation. It is not
  tested in game, except the checks stated above.
- The Sapporo (`ship_ter_l_flagship_01`), from version 15 of DLC Patches. Its four
  engine slots, two L shield slots, eight M shield slots and eight M turret
  slots also take ordinary L-ship equipment. Only hittable M shields and M
  turrets fit. The Mk2 Sapporo has the same slots, so it gets the same gear.
  By the fit rule, with all DLCs and Player Shipyard loaded, the counts are:
  engines 2 to 14, L shields 6 to 23, M shields 6 to 24, and M turrets 6 to 45.
  One of the 24 M shields is a Xenon item that has no player blueprint.
  - Still not fitted: the main gun, which stays the Sapporo's own. Unhittable M
    gear, mining turrets and ship-specific gear also do not fit.
  - Fitting does not grant blueprints. The gear is obtained as before.
  - Not tested in game. This includes whether the game accepts slots that are
    marked both `advanced` and `standard`.
- The Xenon H (`ship_xen_l_terraformer_01`), from version 17 of DLC Patches. Its six engine
  slots, two L shield slots, 18 M shield slots, two L turret slots and 16 M turret slots
  also take ordinary gear of their size. Xenon gear still fits, because the `xenon` tag stays.
  By the fit rule, with all DLCs and Player Shipyard loaded, the number of items that fit
  goes from 1 to 16 for engines, from 2 to 27 for L shields, from 1 to 27 for M shields,
  from 1 to 22 for L turrets and from 1 to 49 for M turrets. These counts come from the
  files and are not checked in game. They include a few
  Xenon items that have no player blueprint, and two Kha'ak items (one M shield and one
  M turret) that match by tag. The equipment screen is expected to hide the Kha'ak items.
  Whether it does is not yet checked in game, so a player may see fewer items than the
  counts show.
  - Still not fitted: unhittable M gear, mining turrets, L missile turrets, S and XL gear,
    and the Kha'ak L shield and L turret. The H has no weapon slot, so its weapons do not change.
  - In game (user playtest, 2026-12-04), missile turrets fit the M turret slots. The
    H's missile capacity went up, it took missiles, and the turrets fired. The amount of
    missiles it can carry was not measured. The files say each missile turret has its own
    ammo storage. A dumbfire turret, for example, holds 30. The hull adds no missile storage.
  - Fitting does not grant blueprints. The gear is obtained as before.
  - In game (user playtest, 2026-12-04), NPC Xenon H ships had Xenon gear only. Story and
    Timelines scenario spawns were not checked. Those ships may still spawn with ordinary
    gear. This is accepted.
  - In game (user playtest, 2026-12-04), fitting, flying, firing, and save and reload
    pass. No clipping was reported. That is not a full check of how the models sit on the
    hull.
  - Not yet tested in game: whether the Kha'ak items are hidden on
    the equipment screen, the per-list counts, and whether NPC generated loadouts use the
    matching Kha'ak items.
- Slots that were mandatory stay mandatory. Other gear can be fitted in them,
  but a mandatory slot cannot be left empty.
- The yacht and the four racers have the ware tag `allowloadoutoverride`.
  According to the game's UI files, without it the equipment screen lists only
  the default loadout of these ships. The tag is expected to show the full list.
  This is not yet tested in game.
- NPC ships may also use the opened gear. This is inferred from the files, not
  tested.
- Opening a slot does not make the gear obtainable. Where each opened item comes from:
  - The Astrid engine, shield and turret belong to the Loanshark faction. The
    Pirate DLC grants their blueprints together with the Astrid story trophy, and
    again at game start in the main universe when the player already has that
    trophy. DLC Patches does not grant them. Whether the
    Loanshark docks sell them is not yet confirmed in game.
  - The Envoy engines and shield belong to the Argon, Ministry and Scale Plate
    factions. They are hidden until the player has the Envoy licence
    (`envoy_access`). The Envoy Pack adds that licence when its story starts, in
    the main universe. DLC Patches does not grant their blueprints. The files do
    not show how the player gets them.
  - The racing engines and shields have no owning faction. From version 13,
    DLC Patches no longer grants their blueprints, except the Mk1 racing engine
    `engine_gen_s_racer_01_mk1`, which DLC Patches grants once the player owns
    the Dart blueprint. The four racing shields and the other four racing
    engines come through the game's own Timelines unlocks. Saves keep the blueprints
    they already have. Not yet tested in game.
  - The Xperimental shield belongs to the Terran faction. From version 13,
    DLC Patches no longer grants its blueprint. It comes through the game's
    own Timelines unlocks. In the game the shield is a Terran ware, so a Terran
    representative may also list it. Not tested in game.
- Not changed, and kept as before:
  - The yacht's two main weapons. Only the yacht weapon test can change that.
  - The Manticore's turret slots. They still take only the scrap beam. The
    planned change was dropped. The scrap beam is the Manticore's tow beam, and
    normal turrets in those slots could stop NPC Manticores from salvaging. Its
    engine and shield slots already took normal M gear. They now also take the
    opened Envoy and Astrid engines and shields.
  - Ship-specific main weapons. The Terran destroyer main battery, the
    Asgard's main beam and the Sapporo's launcher array stay ship-only. This
    is a deliberate choice, so they are not opened to other ships.
  - The Ventures engine and laser and the Manticore scrap beam. Each has its
    own visible model, so they wait for a visual test.

### Timelines ships

Eight ships of the Timelines DLC can be built by the player, with no build
limit: the Sapporo, Odachi, Cutlass, Xperimental Shuttle, Dart, Elite Sport,
Theseus Sport and Kestrel Sport. From version 13 of DLC Patches, the ships
have no owner, as in the base game. No faction's representative is expected
to sell their blueprints, and NPC yards are not expected to list them.

- The blueprints come only through normal Timelines play: the scenario
  ratings, claiming and researching the abandoned ships, and the epilogue.
  DLC Patches does not grant them, except the Mk1 racing engine. See "Blueprints".
- Saves keep the blueprints they already have. Saves are not otherwise
  changed.
- The one-ship build cap stays lifted for the Dart, the Xperimental Shuttle
  and the three sport racers (Elite Sport, Theseus Sport and Kestrel Sport).
- The ships stay eligible for a custom game start. Whether they still appear
  there now that they have no owner is not yet tested in game.
- The Sapporo's slots take ordinary L gear from version 15 of DLC Patches. See
  "Gear for each ship class". The four racers (Dart, Elite Sport,
  Theseus Sport and Kestrel Sport) take racer engines and racer shields in
  their engine and shield slots, and also the normal S engines and shields of
  their class. See "Gear for each ship class".

### Blueprints

- DLC Patches grants the blueprint for the Pirate battleship gatling turret.
- DLC Patches also grants the Mk1 racing engine `engine_gen_s_racer_01_mk1`
  once the player owns the Dart blueprint. This is checked on load and when the
  Dart blueprint is added. Not yet tested in game.
- The gatling turret grant runs on a new game and on every load of a save. Not
  yet tested in game.
- A blueprint is granted only when the player does not already have it. So it
  is never granted twice.
- From version 13, DLC Patches grants no other Timelines blueprint. The eight
  ships and the other 30 pieces of Timelines equipment come only through normal
  Timelines play. Saves keep the Timelines blueprints they already have.

### Profile flag

Owning the Xperimental Shuttle blueprint makes the game's own Timelines script
mark the Timelines epilogue as completed in your player profile. This is
permanent. It is stored outside the save, applies to all your saves and new
games, unlocks the "epilogue completed" option in custom game starts, and is
not undone by removing the mod. Inferred from the game scripts; not yet tested
in game.

History, for users of versions 3 to 12: those versions granted the Xperimental
Shuttle blueprint themselves, so this mod set the flag. From version 13 the flag
is set only when the game itself grants that blueprint, for example through
normal Timelines play. Not yet tested in game.

### Ventures

This part makes the Ventures ships and equipment usable. It needs the Ventures extension to be loaded. Without it, this part adds nothing. Nothing here is tested in game yet.

- Ships: the Yasur, and Egosoft's three tier variants. In the game they are named Yasur Mk1, Mk2 and Mk3. These are Egosoft's tier names. They are not the Mk2 ships of Player Shipyard. The four ships have no build limit.
- Equipment: three shields (Mk1 to Mk3), the laser and the engine. They are ordinary buildable equipment. They have no venture marking and no "cannot be reinstalled" warning.
- Blueprints: nine are granted on the first new game or load in which the Ventures extension is loaded, and on each later load while it is loaded. They are the four ships and the five equipment items. A blueprint is never granted twice. A save that already has some of them gets only the missing ones.
- Fit: the mod sets the engine and the laser to fit only the Yasur. The shields fit ordinary S ships.
- Owner: all nine wares belong to the player only. Before DLC Patches version 14 they
  belonged to the Argon faction. The effects below are expected. None is confirmed in game.
  - Argon representatives are not expected to list any of the nine wares.
  - Argon wharfs and Argon equipment docks are not expected to sell them. Your own
    docks are expected to offer them.
  - Argon S ships are not expected to fit the Ventures shields.
  - The base Yasur and the five items become eligible for custom game starts. The tier ships are expected to stay out of them. Custom game start eligibility with the owner set to player is not checked.
- Tier loadouts: each tier comes with a ready-made loadout. It uses the Ventures engines, shields and laser. It also uses ordinary weapons, thrusters and flares. Only Player Shipyard grants the three thrusters. This mod does not grant the blueprints for the flares, the gatling gun or the plasma gun.
- Prices and build recipes: the five equipment items follow the vanilla items of the same mark. The shields follow the Argon S shield of the same mark. The laser follows the S Pulse Laser Mk1. The engine follows the Argon S All-round Engine Mk1. The four ships keep their original prices and recipes.
- Strength: the items are considerably stronger than the items they are priced against. The shields recharge about three times as fast as the Argon shield of the same mark. The engine has more thrust than the S Mk3 all-round engine of any race. The laser fires slowly and hits hard. It is not a faster pulse laser. This was a deliberate choice. The playtest is to judge it.
- "Player" build recipes: with Player Shipyard installed and Ventures loaded, each of the nine wares also has a "Player" build recipe, made from raw resources. Without Player Shipyard, they build with the standard recipe. With Player Shipyard but without DLC Patches, these recipes have no effect, because the wares stay hidden. Without Ventures loaded, no recipe is added.
- Online: the mod does not use, restore or change online ventures or the online inventory. It only changes ware data in your own single-player game.

### Yacht patch files held back

Two yacht patch files are in the repository and listed in the project. The
build does not install them. The yacht engine and yacht shield patches are
installed; see "What it changes". The DLC Patches project lists 136 items, and
the build installs 134 of them. Each held-back file has a reason:

- `ship_gen_m_yacht_01_a_macro.xml`: removes the yacht's default loadout. The
  Pirate story creates yachts without a loadout of their own, so they rely on the
  default one. Installing this file could leave them without engines, shields or
  weapons.
- `weapon_gen_m_yacht_01_mk1.xml`: would make the yacht weapon fit Khaak and
  Xenon M ships. Whether normal medium weapons can fit the yacht is for the test
  in "Yacht weapon test".

### Player Shipyard

- Version 18 also adds five PLA Mk1 copies of researchable Xenon items. They
  carry the Xenon values, and ordinary S and M ships are meant to fit them:
  - PLA S Combat Engine Mk1 and PLA M Combat Engine Mk1: the S and M engines.
  - PLA S Needler Gun Mk1: a small gatling weapon.
  - PLA M Plasma Cutter Beam Mk1: a medium beam.
  - PLA M Needler Turret Mk1: an unhittable medium gatling turret, meant for
    the medium turret slots of M ships only.
- Their prices are the Xenon prices. Their build recipes are scaled from PLA
  items of the same size and kind, in proportion to the price.
- Each blueprint is granted when you own the blueprint of the matching Xenon
  item from the Xenon research. The grant is checked at game start, on every
  load, when the research completes and when a blueprint is added. A new game
  does not grant them.
- Only you can own them. No Terran or Pioneer representative sells them, and no
  NPC owns them.
- The two engines are Mk1. They are not gated by the Nanite research, and they
  sit outside the Mk4 to Mk6 engine line. See "Known limitations".
- The beam keeps the Xenon turning rate of 15, so it fires almost straight
  ahead. Its range is 2,700 m.
- Version 18 removes the mod's own yacht engine, the Astrid M Engine
  (`engine_pla_m_yacht_01_mk1`). Use the game's Astrid engine instead. It is
  stronger: forward thrust 2415, against 1727.52 for the removed engine. No
  blueprint is added. Ships that carry the removed engine are not refitted
  automatically; see "Known limitations". The files are listed in "Removed
  files: Player Shipyard yacht engine" below.
- Version 16 removes the mod's own yacht shield, the Astrid M Shield Generator.
  Use the game's Astrid shield instead. Ships that carry the removed shield are
  not refitted automatically; see "Known limitations". The files are listed in
  "Removed files: Player Shipyard yacht shield" below.
- Player Shipyard lists DLC Patches as an optional dependency. Its game starts
  list the Pirate battleship gatling turret, and only DLC Patches defines that
  turret. What a game start does without DLC Patches is not yet tested in game.
- The medium laser turret uses the Argon medium laser turret model. This applies
  to its M-ship version and to its large-ship (hittable) version. The stats are
  unchanged. Before, the M-ship version fitted only four Xenon ships, so none of
  your ships could take it. Both macros are local-only files. See "What is not in
  this repository".
- Version 15 adds the M shield Mk6, in both M versions:
  `shield_pla_m_standard_01_mk6` and `shield_pla_m_standard_02_mk6`. The M01
  version has a capacity of 13,903, a recharge of 538 and a delay of 12.83 s.
  Its average price is 1,703,680 Cr, in a range of 1,533,312 to 1,874,048 Cr.
  The M02 version keeps the values of version 15: a capacity of 11,664, a
  recharge of 399 and an average price of 1,319,669 Cr, in a range of
  1,187,702 to 1,451,636 Cr. Both versions take 20 s to build.
- Like the S and L Mk6 shields, it needs Nanite Production III. Like the other
  Mk4 to Mk6 shields, it is owned by the player only. Its blueprint comes with that
  research, not on a new game. The Cheats module blueprint option (on by default)
  and its starting blueprints option also add it. Terran and Pioneer
  representatives are not expected to list it. Not yet confirmed in game.
- It is derived from the Terran M Mk3 shield by the same rule as the other Mk4
  to Mk6 shields. Its M01 capacity is 1.43 times the Terran capacity, and its
  average price is 2.11 times the Terran average price. The M02 version keeps
  the ratios of version 15: 1.2 and 1.63. See "Known limitations".
- Both M Mk6 shields use the Mk5 icons. The large-ship (hittable) version keeps
  the Xenon model of its Mk5 version. Both macros, their icons and their text
  entries are local-only files. See "What is not in this repository".

Nothing in this section is tested in game yet. The open points are listed in
"Known limitations".

### Removed files: Player Shipyard yacht shield

Version 16 removes the mod's own yacht shield, `shield_pla_m_yacht_01_mk1`. Its
macro file and its icon file are no longer part of the mod.

If you update an installed copy by hand, delete these two old files from the
installed Player Shipyard folder:

- `<your X4 Foundations folder>\extensions\PlayerShipyard\assets\props\SurfaceElements\macros\shield_pla_m_yacht_01_mk1_macro.xml`
- `<your X4 Foundations folder>\extensions\PlayerShipyard\assets\fx\gui\textures\upgrades\shield_pla_m_yacht_01_mk1_macro.gz`

The build does not delete files. Delete the two files as part of the update. If
the macro file stays after the index is updated, it is stale but harmless. If
the macro file is deleted but the old index entry stays, the game logs a
"Missing component macro" error.

### Removed files: Player Shipyard yacht engine

Version 18 removes the mod's own yacht engine, `engine_pla_m_yacht_01_mk1`, the
Astrid M Engine. Its macro file and its icon file are no longer part of the mod.

If you update an installed copy by hand, delete these two old files from the
installed Player Shipyard folder:

- `<your X4 Foundations folder>\extensions\PlayerShipyard\assets\props\Engines\macros\engine_pla_m_yacht_01_mk1_macro.xml`
- `<your X4 Foundations folder>\extensions\PlayerShipyard\assets\fx\gui\textures\upgrades\engine_pla_m_yacht_01_mk1_macro.gz`

The build does not delete files. Delete the two files as part of the update. If
the macro file stays after the index is updated, it is stale but harmless. If
the macro file is deleted but the old index entry stays, the game logs a
"Missing component macro" error.

## Yacht weapon test

`VS_YachtWeaponTest` is a test only. It lets normal medium weapons fit the
yacht's two main weapon slots, so you can see how they look and fire there.

- The normal build never installs it. It is not in the Visual Studio solution.
  You copy it by hand, as described below.
- It needs DLC Patches and the Pirate DLC. It starts switched off.
- You need an Astrid in your game, and normal medium weapons to fit on it. A
  new creative custom game will do. Add the Astrid as a player-owned ship, and
  make sure the start gives you the blueprints or wares of a few normal medium
  weapons. For example: the M Bolt Repeater Mk1 and the M Beam Emitter Mk1 (base
  game), and the BOR M Ion Pulse Railgun Mk1 (needs the Boron DLC). How to set
  this up in the start is not yet tested.

To install:

1. Copy the folder into the game's `extensions` folder, under the name
   `YachtWeaponTest`. Leave out the `.xsd` files. Replace `<repo>` with the
   path to your copy of this repository, and `<game folder>` with your X4
   Foundations folder:

   `robocopy "<repo>\VS_YachtWeaponTest" "<game folder>\extensions\YachtWeaponTest" /E /XF *.xsd`

   Robocopy exits with code 1 when it has copied files. That is normal.
2. Start the game. Open the Extensions menu, switch on "Yacht Weapon Test",
   and restart the game.
3. Use a throwaway save: a new creative custom game, or a copy of a save you do
   not need. Open the yacht's two weapon slots. When the test works, they list
   normal medium weapons as well as the yacht's own weapon.
4. Fit a normal medium weapon in both slots. Check it in the ship configuration
   and in flight.

To remove the test:

1. Refit the yacht's own weapon in both slots.
2. Switch off "Yacht Weapon Test" in the Extensions menu, and delete the folder
   `<game folder>\extensions\YachtWeaponTest`.
3. Do not keep the test save.

Warning: use a throwaway save only. A save made with normal weapons on the yacht,
and then loaded with the test switched off, has not been tested.

## Cheats

The Cheats mod does three things. It adds the Cheat Script order. It adds the
Spawn Ship order. It also sets the values and extras of 85 equipment mods, the
mods you craft and fit to ships and weapons. The mod has 8 files. It needs
Satellite Grid. Player Shipyard is optional.

### Equipment mods

Each of the 85 equipment mods has one fixed value for its main effect and a
fixed set of extra effects. No mod picks its extras at random, and no value is
a range.

Each value is set to the best end of its 9.00 range. No value is above the
9.00 range. In plain words:

- For most values, higher is better. The mod uses the highest value the game
  allows.
- For charge time, recharge delay, mass, drag, and the two travel drive times
  (travel attack time and travel charge time), lower is better. The mod uses
  the lowest value the game allows.
- Radar visibility uses its most negative value. A more negative value makes
  the ship harder to detect.
- Region damage reduction is higher is better, so it uses the highest value.
- A penalty, which makes a mod worse, uses its mildest end.

37 mods changed in version 3. The three Timelines scenario mods are not
changed.

The 20 mods that used to pick their extras at random now always give the same
extras. The names below are the end of the ware ids. Each full id starts with
`mod_weapon_`, `mod_engine_`, `mod_ship_` or `mod_shield_`.

| Mods | Extras now always given |
|---|---|
| Medium variant 1 weapons: `damage_01_mk2`, `cooling_01_mk2`, `sticktime_01_mk2` | Reload, charge time |
| Medium variant 2 weapons: `damage_02_mk2`, `cooling_02_mk2`, `sticktime_02_mk2` | Reload, lifetime |
| Medium variant 3 weapons: `damage_03_mk2`, `cooling_03_mk2`, `sticktime_03_mk2` | Charge time, lifetime |
| Mk2 surface element weapon: `surfaceelement_01_mk2` | Charge time, lifetime |
| Mk3 weapons: `damage_02_mk3` | Cooling, reload, sticktime |
| Mk3 weapons: `speed_01_mk3` | Damage, reload, lifetime |
| Mk3 weapons: `mining_01_mk3` | Damage, cooling, reload |
| Mk2 forward thrust engine: `forwardthrust_01_mk2` | Rotation thrust |
| Mk2 boost thrust engine: `boostthrust_01_mk2` | Boost duration, boost acceleration |
| Mk2 travel thrust engine: `travelthrust_01_mk2` | Travel start thrust, travel attack time |
| Mk2 ship mods: `mass_01_mk2`, `drag_01_mk2` | Max hull, radar range |
| Mk2 shields: `shield_capacity_01_mk2`, `shield_rechargerate_01_mk2` | Recharge delay |

The extras are the ones the game weights highest, and a tie goes to the one
listed first. The reload extra is kept on the six medium variant 1 and 2
weapons, even though it has the lowest weight. The game's own comments name
these variants by reload rate.

Other changes:

- Three engine extras are back to their 9.00 effects. `boostthrust_01_mk2` and
  `boostthrust_01_mk3` give boost acceleration, not rotation thrust.
  `forwardthrust_01_mk3` gives strafe acceleration, not strafe thrust.
- These penalties moved to their mildest end: `damage_02_mk1`, `damage_03_mk1`,
  `damage_05_mk2`, `cooling_05_mk2`, `rotationthrust_02_mk1`,
  `forwardthrust_02_mk2`, `boostthrust_02_mk2` and `travelthrust_02_mk2`.
- `damage_05_mk2` and `cooling_05_mk2` give reload 2 every time.
- `surfaceelement_01_mk2` has a primary value of 1.3.
- Radar visibility of `radarcloak_01_mk1`, `_mk2` and `_mk3` is -0.45, -0.35
  and -0.8.
- Region damage reduction of `regiondamage_01_mk1` and `_mk2` is 0.9 and 0.65.
  The Mk3 mod stays at 1.0.
- `rotationthrust_01_mk3`, `boostthrust_01_mk3` and `travelthrust_01_mk3` list
  2, 4 and 6 extras. The limit now matches the number listed.

### Cheat Script order

- The order is in the Navigation category.
- It runs once and ends. It used to wait 1 to 2 hours before ending.

To start it, set it as the ship's default behaviour:

1. Select a ship that has a pilot, is not the ship you are flying, and has no
   commander.
2. Open the Behaviour tab.
3. Choose Set default behaviour.
4. Choose "[VASS] Cheat Script", set the options, and choose Confirm.

- The game warns that setting a default behaviour removes all existing orders
  on the ship.
- When the run ends, the order removes itself as the ship's default behaviour.
  The ship then has no default behaviour from this order. Give the ship a new
  default behaviour if you want it to do something else. To run the order
  again, set it as the default behaviour again. What the ship shows after the
  run is not yet playtested.
- The run ends with an "Awaiting orders" message. If the ship receives another
  order in those few seconds, the whole run may start again once that order is
  done. The blueprints would be granted again, and the grid and beacons placed
  again. This is possible. It has not been seen in the game.
- Each run places new beacons. It does not remove old ones.
- The satellite type option (1, 2, 3 or 4, default 3) is now passed to the
  satellite grid. Before, the grid did not receive it.
- Type 4 (the Ultra Advanced Satellite) needs Satellite Grid 6. With an older
  Satellite Grid, type 4 places no grid. The script stops, and the reason shows
  only in the debug log, when Print debug output is on (not reachable in the release game).
- With "Find Anomalies" or "Find Data Vaults" on, the order places a beacon
  within 15 km of each anomaly or data vault. Its name shows "SG - " and
  the sector name. It is named only when it is created.
- The three blueprint options (stations, modules and ships) skip wares that
  the game marks as not for the player. These include all Kha'ak ships and
  equipment, the older Xenon ships and most older Xenon equipment, spacesuit
  equipment and some special station modules, such as the player HQ production
  module. The Xenon equipment of the game's Xenon research is not marked, so the
  module option grants it: the Xenon S and M engines, S and M shields, the
  hittable M shield, the S gatling, M laser, M beam and M mining laser, the two M
  gatling turrets, the L engine, the two L shields and the L plasma turret. The
  ship option also grants the four newer Xenon S and M ships and the Xenon
  terraformer, which are not marked either. This comes from the ware tags. Not
  yet confirmed in game. The module option is on by default. It
  grants every equipment ware that is not research, software, missiles or
  marked as not for the player. So with it on, the eight Terran weapons and the
  two M Mk6 shields are granted too. All of them carry the "equipment" tag.
- The starting blueprints option ("Add starting BluePrints", off by default)
  also names the two M Mk6 shields, `shield_pla_m_standard_01_mk6` and
  `shield_pla_m_standard_02_mk6`. Without Player Shipyard these wares do not
  exist, as for the other Player Shipyard wares in this option.
- The module option also grants the five PLA Mk1 copies of the Xenon items,
  because they carry the "equipment" tag. Not yet confirmed in game.

### Spawn Ship order

- The order is in the Navigation category.
- It runs once and ends. Like the Cheat Script order, it removes itself as the
  ship's default behaviour when the run ends.
- It spawns up to 10 ships in one run. The count slider goes from 1 to 10.
- Spawning many large ships at once can slow the game. Save your game first.
- Not tested in game. The steps below are taken from the script files.

To start it:

1. Select a ship that has a pilot and is not the ship you are flying.
2. Open the Behaviour tab.
3. Choose Set default behaviour. The game warns that this removes all existing
   orders on the ship.
4. Choose "[VASS] Spawn Ship". In the Ship list, pick the ship to spawn.
5. Set the number of ships with the Number of ships slider. The default is 1.
6. Choose Confirm.

Where the ships appear:

- Normally, the ships appear within about 5 km of the ship you fly.
- If you are docked at a station, or walking on a station, the ships appear
  within about 15 km of the station, outside its plot box.
- If you are docked at a carrier, the ships appear within about 5 km of the
  carrier.
- In a local highway, you are inside a sector, so the ships appear near your
  moving ship.
- The distances and the placement above are not tested in game.
- If you are in a spacesuit in space, nothing is spawned. The logbook shows a
  message. Sit in your ship and set the order again.

What you get:

- Each ship belongs to you.
- Each ship gets its gear at level 0.5, variation 0. The design calls this the
  Medium preset level. The script does not compare it with the in-game preset.
  Not yet tested.
- The gear comes from the ship's maker race. The script checks the races in
  this order: Terran (also used for Pioneer ships), Boron, Split, Xenon, Kha'ak,
  Paranid, Teladi and Argon. The first race that matches is used. A ship with
  no known race gets Argon gear.
- The script asks for an AI pilot of your race. It does not set the crew, so
  the game's default crew is used. The pilot and crew are not tested in game.

Which ships are in the list:

- The list has every ware tagged as a ship. This includes Xenon and Kha'ak
  ships, and ships from other mods. The order of the list is not known.

The logbook:

- Each run writes one logbook entry, titled "Spawn Ship". After a successful
  run it reads, for example, "Spawned 2 of 3 <ship name> near <station or ship
  name>." The first ship is shown on the map.
- If a run fails, the logbook says why:
  - No ship was chosen.
  - The chosen ware has no ship model that can be spawned.
  - You are in a spacesuit, or not in a ship or station.
  - Your ship is between sectors, for example in a super-highway.
  - The ship could not be created.

### Existing saves

- A ship that was running the old repeating order runs it once more after
  loading, with its saved settings. Then the order ends. If it was the ship's
  default order, the script cancels it so that the ship gets a new
  default order.
- Mods already installed on ships are expected to keep the values they rolled.

### Removed file: `md\setup.xml`

Version 3 removes `md\setup.xml`. That file removed a condition from one of the
game's own start-up cues. The mod no longer changes that cue.

If you update an installed copy by hand, delete the old file from the
installed Cheats folder: `<your X4 Foundations folder>\extensions\Cheats\md\setup.xml`.
The build does not delete files. If the old file stays, it still changes the
cue.

### Not yet tested in game

These were checked against the game files and by script only:

- That all the fixed extras apply when a mod is crafted.
- The direction of radar visibility, region damage and reload. The directions
  come from the game's own stat descriptions.
- Old saves, as described above.
- That the order runs once and ends, and that its beacons, satellites and
  blueprints work as described.
- Spawn Ship: that the chosen ship is spawned, and what the ship and the
  logbook show after the run.
- Spawn Ship: whether the spawned ships have an AI pilot, and how many crew they
  have.
- Spawn Ship: whether the gear matches the in-game Medium preset.
- Spawn Ship: whether Xenon and Kha'ak ships are yours and take orders.
- Spawn Ship: a seated, docked ship, and a player walking on a station, spawn
  outside that station or carrier.
- Spawn Ship: the contents and order of the ship list, and whether hidden or
  limited ships appear.

## Install and build

Build the mods from the source files. The projects copy the files into your
game folder.

1. Install Visual Studio with the C++ build tools, the `v145` platform toolset
   and a Windows 10 or Windows 11 SDK. The solution was saved by Visual Studio
   version 18.
2. Set a user environment variable named `X4_GAME_DIR`. Its value is the path
   to your game folder, `<your X4 Foundations folder>`. This is the folder that
   contains the `extensions` folder. Restart Visual Studio after you set it.
3. Move any old `extensions\SatelliteGrid` folder, any old
   `extensions\PlayerShipyard` folder and any old `extensions\DLCPatches`
   folder out of the `extensions` folder. Move them, do not rename them in
   place. The game loads every folder inside `extensions`. The build does
   not remove old files, so do this before step 6. The old `DLCPatches`
   folder must go before you build this version. If it stays, its old ship
   list and its two Split hull patches keep loading.
4. Open `VS_X4Mods.sln` in the repository folder.
5. Set the configuration to `Release` and the platform to `x64`. The `Win32`
   configurations do not copy any files.
6. Choose Build, then Build Solution.
7. Each project copies its files to `%X4_GAME_DIR%\extensions\<installed folder>`.
   The installed folder names are in the table above.
8. The build copies files into the game folder. It does not remove files that
   are already there.
9. Start the game. Open the Extensions menu and check that the six mods are
   listed and enabled. If you want the Ventures ships and equipment, also check
   that the Ventures extension is listed as loaded. DLC Patches loads without
   it. Start a new game. Saves from the old merged mod do not
   work with these mods.

Player Shipyard needs the Terran, Split, Pirate, Boron and Timelines DLCs. Boron
is new in version 4 of Player Shipyard. Timelines is new in version 6.

The Envoy Pack is optional for DLC Patches. Its patches are expected to do
nothing without it. See "DLC Patches".

Ventures is optional for DLC Patches and for Player Shipyard. The Ventures ships, the Ventures equipment, their blueprints and their "Player" recipes need the extension loaded.

### Player Shipyard production modules

The 227 production module macro files of Player Shipyard are not in this
repository. A script writes them from your own copy of the game. Run it after
you clone the repository and before you build.

You need:

- Python 3.12 or newer. The script uses only the standard library and
  `VS_PlayerShipyard\tools\genlib.py`, which lies next to it. Keep both files
  together.
- An unpacked copy of your X4 Foundations 9.00 game files, with its
  `extensions\ego_dlc_*` folders. The script reads the files only. It does not
  unpack anything, and it does not copy game files into the repository.

Steps:

1. Open a command prompt in the repository folder.
2. Run the script with the path to your unpacked game folder:

   `python VS_PlayerShipyard\tools\gen_production_modules.py --game <unpacked game folder>`

3. To compare the files without writing anything, add `--check`. The script
   exits with 0 when the files are up to date. It exits with 1 when a file
   would change, or when a stale macro file is found. It exits with 2 when it
   stops on an error, for example when the game folder is wrong.

What the script writes:

- Marked regions in six tracked files: `VS_PlayerShipyard\libraries\wares.xml`,
  `VS_PlayerShipyard\index\macros.xml`, `VS_PlayerShipyard\libraries\icons.xml`,
  `VS_PlayerShipyard\md\playershipyard_nanite.xml`,
  `VS_PlayerShipyard\VS_PlayerShipyard.vcxproj` and
  `VS_PlayerShipyard.vcxproj.filters`. Only the lines between the marker pairs
  change. Do not edit lines between the markers by hand. The next run replaces
  them.
- The text region of `VS_PlayerShipyard\t\0001.xml`, if that local text file
  exists.
- 227 macro files in `VS_PlayerShipyard\assets\structures\production\macros`:
  180 Mk2, Mk3 and Mk4 files and 47 raw files.
- It deletes files in that macro folder whose names have the shape
  `prod_pla_..._nanite<number>_macro.xml` or `prod_pla_..._raw_macro.xml`, if
  the run did not write them. Do not keep your own files with these names in
  that folder.

### Player Shipyard Mk2 ships

The 30 Mk2 ship and build module macro files are not in this repository. A second
script writes them from your own copy of the game. It is separate from the
production module script. You can run either one alone, or both.

You need:

- Python 3.12 or newer. The script uses only the standard library and
  `VS_PlayerShipyard\tools\genlib.py`, which lies next to it.
- An unpacked copy of your X4 Foundations 9.00 game files, with its
  `extensions\ego_dlc_*` folders. The script reads the files only.

Steps:

1. Open a command prompt in the repository folder.
2. Run the script with the path to your unpacked game folder:

   `python VS_PlayerShipyard\tools\gen_mk2_ships.py --game <unpacked game folder>`

3. To compare the files without writing anything, add `--check`. The script
   exits with 0 when the files are up to date. It exits with 1 when a file
   would change, or when a stale macro file is found. It exits with 2 when it
   stops on an error, for example when the game folder is wrong.

Both scripts also run with `python -I`, which keeps the current folder off the
module search path.

What the script writes:

- Marked regions, `GENERATED:010`, in `VS_PlayerShipyard\libraries\wares.xml`,
  `VS_PlayerShipyard\index\macros.xml`, `VS_PlayerShipyard\libraries\icons.xml`,
  `VS_PlayerShipyard\md\playershipyard_mk2.xml` and the two project files. Only
  the lines between the marker pairs change.
- The Mk2 names, on text page 414163 of `VS_PlayerShipyard\t\0001.xml`, if that
  local file exists.
- 29 ship macro files: 16 in `VS_PlayerShipyard\assets\units\size_l\macros`, 1 in
  `VS_PlayerShipyard\assets\units\size_m\macros` and 12 in
  `VS_PlayerShipyard\assets\units\size_xl\macros`. They have a higher hull
  value and lower mass, inertia and drag values than the standard ships.
- The XL ship build module macro, in
  `VS_PlayerShipyard\assets\structures\buildmodule\macros`.
- It deletes files in the ship size `macros` folders under
  `VS_PlayerShipyard\assets\units`, and in the build module folder above, whose
  names have the shape
  `ship_pla_<race>_<size>_..._mk2_macro.xml` or
  `storage_pla_<race>_<size>_..._mk2_macro.xml`, if the run did not write them.
  Do not keep your own files with these names in those folders. The mod's own
  ships have no race part in their names, so they are not affected.
- A run may create `VS_PlayerShipyard\tools\__pycache__`. Git ignores that
  folder.

The script covers 217 candidate ships. The 29 ships above are released: the 27
combat ships and the two Timelines ships. The two Timelines ships are added in
every `SCOPE` setting. The `SCOPE` setting at the top of the script selects the
others. Changing it writes more files. Not tested in game.

## What is not in this repository

This repository holds code only. The following files exist in the author's
working copy and are left out on purpose. Without them, the mods are
incomplete.

- `VS_PlayerShipyard/t/0001.xml`, the English text page. It contains Egosoft
  text. Player Shipyard has no English text in this repository. The names and
  descriptions of the nanite research and modules are on this page too. The
  names of the Mk2 ships are on page 414163. The names and descriptions of the
  five PLA Mk1 copies are also on this page.
- `VS_PlayerShipyard/assets/`: the textures and the macro files. No component
  files remain there. The ships reference Egosoft's Terran DLC ship definitions
  and models by name. No Egosoft model or ship definition file is in this
  repository or in the mod. The 227 production module macros and the 30 Mk2
  ship and build module macros are copies of Egosoft's macros with changes. The
  scripts in "Install and build" write them from your own copy of the game.
- The five macros of the PLA Mk1 copies of Xenon items are local files. Their
  icons are copies of game icons, and they are local files that are not
  included.
- `VS_DLCPatches/extensions/ego_dlc_pirate/md/story_thefan.xml`. It patches a
  story script from a paid DLC.
- Other files under any `assets/` folder: models, textures and full game
  files. The XML diff patches under `assets/` are included, plus three satellite
  macros.
- The `.xsd` schema files, which belong to Egosoft.

Some files from the old merged mod were never listed in its project and are not
installed by these mods. Their fate is not decided.

A clone of this repository has not been built. The projects list some files
that are not in the clone, so a build from a clone may report missing files.

## Known limitations

- Debug output: the "Print debug output" option is marked advanced in every order that has it except Satellite Grid, where it is visible from version 9 on. The other orders (the Loot and Salvage Abandoned Ship Explorer and Lockbox Collector, Cheats, and the Fleet Tools trade order) still mark it advanced. Advanced settings are hidden in the release game, so those options cannot be reached there. The debug lines that this README describes for those orders cannot be produced in the release game. A fix is planned in a later task.
- Not tested in the game. Behaviour, load order and optional dependencies are
  not yet confirmed.
- Satellite Grid restock: if the station runs out of resources while the ship
  is on its way, the ship can wait docked at that station. To move on, cancel
  the ship's Equip order in the order list. The ship then tries the next
  station. A time limit that moves on by itself is a planned follow-up. Not yet
  confirmed in game.
- Loot and Salvage: the eject, crew and capture numbers are estimates from the
  formulas. They are not measured in game.
- Loot and Salvage: some game features used by the scripts are not yet confirmed
  in game. These are the time ranges in waits, the chance setting on claims and
  hail options, and the rounding of the eject chance.
- Loot and Salvage: whether a cancelled standing Lockbox Collector order stays
  cancelled is not yet confirmed in game.
- Loot and Salvage: the filter for story, research, trap and mission crates
  works from each crate's properties. A crate with other properties may still be
  collected. Not yet confirmed in game.
- Loot and Salvage: within one number of gates, the distance order is approximate.
  It may be off by a few hundred metres.
- Loot and Salvage: the Abandoned Ship Explorer flies to a ship before it checks
  for a free pod slot. A failed claim can waste a trip.
- Loot and Salvage: marine restock is not yet tested in game. Not yet confirmed:
  the game accepts the marine order, the charge matches the estimate, and the
  refund covers marines that cannot be added.
- Loot and Salvage: the stop and the skipped-station list assume the explorer
  order keeps the same identity during the refit. Not yet confirmed in game.
- Loot and Salvage: restock uses the net change of all your money during the
  trip. Trade income or spending in that time can cause a false stop, or hide a
  charge. At most one charge can be hidden per reachable station, and each one
  is capped by "Max price per restock". Keep your money steady when you test.
- Loot and Salvage: a charge cannot be undone once the refit is processing.
  Cancelling the refit later does not give the money back.
- Loot and Salvage: the price per marine is an estimate. The real charge can
  differ.
- Loot and Salvage: restock works only at zero marines. It does not add marines
  to a ship that still has some.
- Loot and Salvage: if you replace the explorer order during a refit, the new
  order may stop restocking when money was taken. Not yet confirmed in game.
- Loot and Salvage: the pod slot check at the claim may give a wrong answer for
  a ship in a far, unloaded sector. Not yet confirmed in game.
- Loot and Salvage: the distance order for ships three or more gates away is not
  yet confirmed in game.
- Loot and Salvage: a save made in the middle of a scrap delivery may resume at
  a different step. Not yet tested in game. For marine claims, see "Saves".
- Loot and Salvage: the lockbox opening for your own ship still has the Paranid
  story step from version 2. It may run in a flow it was not written for.
- Loot and Salvage: where the debug files are written in the game is not yet
  confirmed.
- Loot and Salvage versions 3, 4, 5 and 6 have not been playtested yet.
- Loot and Salvage 6: the six race options show as normal rows after the fix to the advanced flag. Not yet checked in game (playtest P1).
- Loot and Salvage 6: the races of the marines are not checked after delivery.
  The script pays for the order. It does not check the races on board, and the
  debug line that would show them is not reachable in the release game. If the game only prefers the chosen races, you can get other races, and
  you pay for them, within "Max price per restock". Not yet confirmed in game.
- Loot and Salvage 6: an order with more than one accepted race is not yet
  confirmed in game. The game may refuse it, and the explorer then retries once
  with one race. The game may also accept it and not limit the races. Not yet
  tested.
- Loot and Salvage 6: the fill order (most crew first) depends on the game
  sorting the races by their crew. Not yet confirmed in game.
- Loot and Salvage 6: message 125 can show when the races are not the cause, for
  example when no station can be used at all. See "Accepted races".
- Loot and Salvage version 5: the captain is sometimes not recognised after a
  claim, and a boarding pod is sometimes left behind. The cause of this is not
  proven. The fix in version 5 is not yet tested in game, and it may not solve
  the problem.
- Loot and Salvage version 5: the waits before a claim (about 1 second for a
  ship near you, and 1 to 3 seconds for a ship far away) are set in the script.
  They are not measured. If the boarding pod is not ready in time, the claim
  trace should show it.
- Loot and Salvage version 5: boarding pods that the old version left in a save
  are not cleaned up. Count your boarding pods before a test, so that you can tell
  old pods from new ones.
- Loot and Salvage version 5: if the claim script is cut off before the claim,
  the boarding pod and the marine are lost, and the ship stays ownerless. The
  claim trace shows this case.
- Loot and Salvage version 5: if the claim script is cut off inside the claim
  itself, the mod may miss the abort, and the claim may not be completed. Not
  tested.
- Loot and Salvage version 5: if the marine is killed, the abort handler is
  meant to do nothing. Not yet tested.
- Loot and Salvage version 5: the mod does not destroy the claimed ship if the
  claim script restarts after the claim on load. A guard is in the script for
  this. Not yet tested.
- Loot and Salvage version 5: two ships that claim the same target within about
  2 seconds can lose the second marine. The game removes everyone on board when
  the first claim completes. The unmodded game has the same window. Not tested.
- Some selectors do not match in 9.00. The game logs errors for
  `order.assist.xml`.
- DLC Patches version 6 removes the Split XL battleship, named Python in game,
  and its main battery weapon. In a save in which the Split or Court factions
  built a Python, the game may log errors for the missing main battery. Those
  ships may lose that weapon. The hull is Egosoft's and should still load. Not
  yet tested in game.
- Nothing in the 2026-11-23 playtest fixes is tested in game. See the
  changelog.
- Several patches are whole-block copies from 2022. Some do not match 9.00 and
  may need rewriting.
- Satellite Grid restock: if the ship's storage is full of other deployables,
  no satellites can be added. The game shows one message and tries again every
  30 minutes. Accepted; not yet confirmed in game.
- Satellite Grid: after a restock, the "finished exploring" message may not
  appear on the next pass if no new satellite was placed. Accepted; not yet
  confirmed in game.
- Satellite Grid: the Ultra Advanced Satellite (mk4) is not tested in game.
- Satellite Grid: the 400 km radar of the mk4 is not tested in the engine.
  Radar range past the edge of a sector may go unused. Not yet confirmed in
  game.
- Satellite Grid: with the automatic radius on, the range is half the sector core
  diameter plus 50 km. If a station or gate is further out than that, the range
  is its distance plus 70 km. The range is never less than 300 km. The map circle
  does not show the extension to a far station or gate. A mk4 grid places only the
  centre satellite when the range is under about 346 km. Above that, it adds rings.
  Not tested in game.
- Satellite Grid 7: Cheat Script grids also use the automatic radius rule. The
  Cheat Script does not set the new option, so the automatic radius applies. Accepted.
- Satellite Grid 7: with "Continue to next sector" on and the cap at 0, the ship
  can restock in several sectors, and each restock spends your credits. Set a cap
  to limit this, or turn Auto restock off.
- Satellite Grid 7: the next sector search counts the empty slots of each candidate
  sector in turn. With many known sectors this may take time. Not measured in game.
- Satellite Grid 7: the next sector choice can be a hostile sector that no blacklist
  covers.
- Satellite Grid 7: the list of unfinished sectors was cleared when the order was
  cancelled, and when a restock interrupted the order. Version 8 changes both. See
  the Satellite Grid 8 items below.
- Satellite Grid 7: after a failed move, the old sector is set back on the order
  without a check that the change took effect. The map circle and the name tag may
  show the wrong sector for a short time. Not yet confirmed in game. Version 9
  checks the change and handles a refusal (see the Satellite Grid 9 items below).
- Satellite Grid 7: no downgrade to version 6 for a running order. Do not run an
  order made with version 7 on version 6.
- Satellite Grid 9: not tested in game. The next sector move for default-behaviour
  and queued orders is checked only by reading the script and by offline checks
  (schema and build). Playtest first.
- Satellite Grid 9: the move relies on the game keeping the same order object
  after the restart that a destination edit causes. If it does not, the
  arrival gets no 206 and no strict blacklist, the order's lists are cleared,
  and the debug line "own-edit marker dropped" shows it. The ship should still
  reach the sector through the normal grid pass. Not confirmed.
- Satellite Grid 9: a refused change shows message 209 once per order. A second
  refusal in the same order is silent until the order is given again.
- Satellite Grid 9: at most five failed moves per check cycle, 15 to 25 seconds
  apart. Accepted.
- Satellite Grid 9: a queued order that was interrupted, then edited to another
  sector and back, may log 206 "moved on from <A> to <B>" although you chose B
  yourself. Only the message text and the strict blacklist are affected; the
  destination is right. Accepted.
- Satellite Grid 7 and 8: with a default-behaviour order and a complete grid, the
  ship did not move on and no message showed. The move was skipped silently.
  Version 9 changes this. Not yet confirmed fixed in game.
- Satellite Grid 9: a save made with version 8 while the ship was in the middle of
  a move-on has not been tested. Downgrading a running version 9 order to version
  8 is not tested either.
- Satellite Grid 8: the Auto restock switch is not yet tested in game. Its
  behaviour is in "Satellite Grid restock".
- Satellite Grid 8: with Auto restock off, a hand restock is picked up at the
  next check, up to 2 hours later. Changing a setting in the order picks it up
  at once.
- Satellite Grid 8: with Auto restock off and an empty ship in a sector that is
  already complete, message 208 still shows. Accepted; no satellite is bought.
- Satellite Grid 8: turning Auto restock off during a restock does not cancel
  that restock. The satellites are bought and placed first.
- Satellite Grid 8: each change of a setting or the sector restarts the pass and
  repeats the "started exploring" logbook line. Accepted.
- Satellite Grid 8: the lists and once-only messages are dropped when the next
  grid order starts, not when the order is cancelled. A cancelled order keeps
  them until then. They are kept across restocks. Not yet confirmed in game.
- Satellite Grid 8: a grid started by the Cheat Script keeps the default setting
  (on). The switch has no effect on it.
- Satellite Grid 8: no downgrade to version 7 for a running order. Do not run an
  order made with version 8 on version 7.
- Satellite Grid 7: all new options and the next sector flow are not yet tested in
  game.
- Satellite Grid: the mk4 blueprint comes the same way as the mk3 blueprint,
  through the Cheat Script blueprint option. Not tested in game. A faction
  representative sale is not confirmed.
- Satellite Grid: a grid order counts only the satellites of its own tier. Mk3
  and mk4 satellites in one sector are not counted together.
- Satellite Grid: the encyclopedia shows the mk3 icon for both the mk3 and the
  mk4 satellite.
- Satellite Grid versions 5, 6 and 7 are checked outside the game only. They are
  not yet playtested. Version 8 was playtested on 2026-12-09 (see its changelog
  entry). To check versions 5 to 7 in game:
  - The order icons, the Player Shipyard module icons and the DLC Patches
    turret icon still show.
  - A newly given Satellite Grid order does not write a log line saying that
    it is infinite but has no sync point.
  - The grid still deploys, says it is awaiting orders, and runs again after
    1 to 2 hours.
- Satellite Grid: an order that was queued or running in an old save may still
  write that log line once. This is expected. Cancel the order and give it
  again.
- Satellite Grid: when a grid pass ends early, for example with an invalid
  destination, a queued order can now take over instead of waiting. Not yet
  confirmed in game.
- Satellite Grid: a queued order may take over as soon as the grid pass starts,
  possibly before any satellite is placed. This comes from the game files. Not
  yet confirmed in game.
- Debug files are off by default, with these exceptions:
  - The Satellite Grid writes its debug files only when "Print debug output" is
    ticked in the grid order's settings. From version 9 that option is visible in the release game.
  - Loot and Salvage's md debug output (the `loot_and_salvage` folder, which
    includes the claim trace, and the `lockbox_collector` and
    `AbandonedShipCleanup` folders) is switched by
    `md/LootAndSalvage_Debug.xml`. The value there is 0 (off). Set it to 100 to
    turn it on. The two orders use their own "Print debug output" option. See
    "Loot and Salvage capture and collectors".
- The Cheats mod can add a Terran ware without requiring the Terran DLC. The
  option is off by default.
- The mod's S and M engines and shields fit its S and M ships. This comes from
  the game files and is not yet confirmed in game. They no longer fit Xenon,
  Kha'ak or XS drone slots, except that with DLC Patches version 10 the M01
  shields fit the Xenon P fighter and the Xenon miner. From version 12, the S
  and M shields and engines also fit the four newer Xenon S and M hulls (see
  "Gear for each ship class"). Corvettes: see DLC Patches version 16. In game, the tag lifts the B and PE default loadout limit (user playtest, 2026-12-04). The six `shield_pla_m_standard_02` shields (Mk1 to Mk6) stay
  L-ship medium shields. From version 17 of DLC Patches, the Xenon H
  (`ship_xen_l_terraformer_01`) also takes the six `shield_pla_m_standard_02` shields (M),
  the six L shields (`shield_pla_l_standard_01`, Mk1 to Mk6) and the Mk2 and Mk3 L engines
  (`engine_pla_l_allround_01`). In game (user playtest, 2026-12-04), one Player Shipyard
  item fitted on the H and worked. The playtest did not report which one, so no item in
  this list is confirmed in game by name.
- The 11 ships use the Terran ships' flight values for acceleration factors,
  jerk and steering. Their mass and drag are changed too. Mass and forward and
  reverse drag are about 9% lower. Inertia and the other drags are about 17%
  lower. The result is estimated at about 10% more top speed and about 20%
  more turning and sideways speed than the Terran ship with a vanilla engine
  of the same size. Sideways acceleration is only about 10% better.
  Storage and hangar values stay the mod's own. The values are flight and
  engine parameters taken from Egosoft's 9.00 ship and engine macros; these
  files stay local and are not published. The L liquid miner's steering
  differs from Egosoft's file at one point. This was not checked again in
  task 004.
- The mod's S and M Mk4 engines are about 9% stronger than the matching Terran
  mk3 engine of the same role. The L Mk2 engine is about 9% stronger than the
  Terran L all-round engine. Ships with them are estimated at about 20% faster
  than the Terran originals. The S Mk5 and L Mk3 engines have about 20%
  more thrust again. Ships with them are estimated at about 44% faster. The L ships have
  one engine instead of three. The three S ships have fewer engines than
  before. The M travel engine is compared with the Terran M travel engine, not
  a combat engine. It is slower than a combat engine on top speed and boost,
  and faster on travel drive. On the frigate, it is estimated at about 6%
  lower top speed and about 30% lower boost than the stock frigate with its
  combat engine. Its boost and travel values come from the matching Terran
  engine. How they work with the 9.00 engine properties is untested.
- The S Mk1 shield matches the researchable Xenon S shield, and the M01 Mk1
  shield matches the researchable Xenon M shield, in capacity, recharge and
  delay. The Mk1 prices are unchanged. The S and M01 Mk2 to Mk6 shields are
  rescaled by the same change, so they are higher than before. Mk3 is the
  midpoint between the Mk2 and the Mk4 of the same size. Mk4 to Mk6 of the S
  shields have 1.5 times the capacity of the Terran shields of the same size,
  and the M01 line has 1.43 times. The Mk4 recharge is 2.83 (S), 2.78 (M01)
  and 2.27 (L) times the recharge of the Terran Mk1 shield of the same size,
  and Mk5 and Mk6 keep their Terran ratio to Mk4. Their average prices are
  2.16 (S), 2.11 (M01) and 1.73 (L) times the average price of the Terran
  shield of the same size and mark: Mk4 against Terran Mk1, Mk5 against
  Terran Mk2 and Mk6 against Terran Mk3. The large-ship (hittable) M02 shield
  line is not rescaled. Its Mk1 matches its own Xenon twin, and its hull is now
  700, as on that twin. Not yet tested in game.
  Some shields are much weaker than before the 2026-11-21 rebalance. The S Mk3
  capacity went from 9380 to 2520 then. The S Mk6 capacity is 3151, against 2520
  before version 18. The three L shields have the disruption stability of the
  Terran L shields.
- The M01 (M ships) and M02 (hittable, L ships) Player Shipyard M shields share
  their names. From version 18 they differ in values from Mk1, and in price from
  Mk2 on. The Mk2 average price is 47,118 Cr for M01 and 37,094 Cr for M02. The
  game links the two as variants of one item, so the encyclopedia may show only
  one set of values. Not yet checked in game.
- Player Shipyard version 18: the S laser and the M laser take the Xenon heat
  values. The S laser and the M laser turret take the Xenon rotation values,
  and the M laser turret loses its own reload line. The M mining laser takes
  the Xenon mining bullet, so it does 15 damage (was 25) and reaches 3,600 m
  (was 4,000 m). Its aim angle is 0.1 (was 0.12). Its beam may look and sound
  mixed, with the Xenon beam on the ordinary mining emitter. Not yet checked in
  game. The turret is expected to fire faster, as the Xenon turret does (up to about
  4 times), because its own reload setting was removed. This is to be confirmed
  in game. Their prices
  match the Xenon wares, and their build recipes are scaled with the price.
  The large-ship twin of the M laser turret takes the same price and recipe.
  Fitted items are expected to take the new values on load (inferred from the
  files). Not yet tested in game.
- The five PLA Mk1 copies of Xenon items (see "Player Shipyard" above) are not
  yet tested in game. Not yet checked:
  - How each weapon looks and sounds on its ordinary model. The copies use the
    Xenon bullets and their firing sounds on generic weapon parts. The number of
    barrels and the animations may differ from the Xenon originals.
  - Whether the five items show and fit as expected on ordinary S and M ships,
    under the player maker.
  - When the blueprints are granted. The grant runs at the times in "Player
    Shipyard" above. Whether the Cheat Script's module option grants the copies
    is also not confirmed.
  - The actual fire rates and damage per second.
  - Whether the Xenon engine sound plays on a player ship.
  - Whether NPC ships ever fit the copies. This is not expected, since no NPC
    owns them.
- The Xenon engines start their travel drive sooner and have more travel thrust
  than the PLA Mk4 engines. The S engine also has more reverse thrust. Both take
  longer to reach full travel thrust: travel attack time 22 against 11 for the S
  engine, and 20 against 18.7 for the M engine. The Mk4 engines have more
  forward thrust: 548.74 against 503 for the S engine, and 1439.6 against 1286
  for the M engine.
- The beam keeps the Xenon turning rate of 15. It turns slowly, so it fires
  almost straight ahead. Its range is 2,700 m. Not yet checked in game.
- Player Shipyard engines and shields are player-only (owner `player`). NPC
  equipment docks are not expected to sell them, or to offer them for your own ships
  either. Fit them at your own docks: a wharf, shipyard or equipment dock. Not yet
  tested in game.
- Engine and shield blueprints are not granted on a new game, except the S and M
  Mk1 to Mk3 shields and the L Mk1 shield. Their prices rise in proportion to the
  benefit over the Terran equivalent. For example, the S Mk4 shield costs about
  2.16 times the price of the Terran S Mk1 shield. The blueprints of the 20
  Nanite-tier items are granted with their research, so they have no buying price.
  Terran and Pioneer representatives are not expected to list the 20 items. Not yet
  confirmed in game.
- The two PLA Mk1 engines copied from Xenon are exceptions to the blueprint,
  price and recipe rules above. Their price is the Xenon price, not one that
  rises with the benefit. Their default recipe is the Mk4 default recipe scaled
  by price. For the S engine, two inputs round to zero and are left out
  (computronic substrate and silicon carbide), so its default recipe is 6 energy
  cells and 2 metallic microlattice. Their "Player" recipe is the Mk4 raw recipe
  scaled by the same ratio, so it is not 15% more than their own default recipe.
  The Mk1 copies have no representative and no NPC owner. Their blueprints come
  from the Xenon research. The three weapons have only the default recipe.
- Each custom engine and shield has two production recipes. The default recipe
  uses Terran intermediate goods, scaled to the benefit. The "Player" recipe
  uses raw materials, with about 15% more material. Choose the "Player" build
  method in game as the preferred build method, globally or per station, to
  use the raw recipe. Whether the equipment dock follows that setting is not
  yet confirmed in game.
- Terran and Pioneer NPC ships are expected not to fit the 20 Nanite-tier items,
  because their owner is the player only. NPC ships that already carry them keep
  them. Not yet confirmed in game.
- Player Shipyard version 19: removing the 18 items from the Terran and Pioneer station-equipment lists in old saves is expected from the files and is not tested in game. The lists decide what equipment new Terran or Pioneer stations are fitted with, not what they stock. Check that a new station is not fitted with them, and that an existing station keeps what is fitted.
- The M shields named `shield_pla_m_standard_01_mk4`, `_mk5` and `_mk6` are linked
  to their `_02_` twins, `shield_pla_m_standard_02_mk4`, `_mk5` and `_mk6`, as the
  Terran M shields are. Expected: they are not listed on their own. All six M Mk4 to Mk6
  shields come by research, not by purchase. Not yet confirmed in game.
- Old saves keep the blueprints they already have, except for the engines and
  shields that were renamed. Player Shipyard version 2 renamed them, so a save
  made before version 2 keeps none of them. Fitted ones are dropped, and their
  blueprints are gone, because the old ids no longer exist. No script removes
  blueprints from old saves. The Nanite grant adds its blueprints on load, once
  their research is done. Ships in an old save are expected to get the new handling
  values. This is not yet tested.
- The L destroyer's three main-gun slots take the Terran destroyer main
  battery. A new game grants its blueprint, but the battery must still be
  produced. The blueprint needs the Terran DLC. The Cheats mod's start-blueprint
  option adds it too, even without the Terran DLC installed.
- The 11 ships now set the 9.00 jerk and steering curve properties too.
  Handling is not yet tested in game.
- The hull of each of the 11 ships is 1.1 times the hull of the Terran ship it
  is based on. The L miners carry 51,300 cargo, the same as the Terran L
  miners. Storage and hangar values stay the mod's own. Not yet tested in game.
- The 11 ships now have the modifiers of their Terran originals. The three S
  ships and the frigate have lower weapon heat: 0.7 on the S ships and 0.8 on
  the frigate. The L miners have 1.25 times the shield capacity, and the
  destroyer has 1.22 times. The frigate has prestige 15. The four L ships have
  shield disruption 10, as the originals do. The hand-made destroyer does not
  get the original's weapon heat penalty of 1.2. Its generated Mk2 version
  still has it. Not yet tested in game.
- The price and the standard ("default") build recipe of each of the 11 ships
  are 1.1 times the original's. Two prices fall: the S fighter 01 average goes
  from 385,380 to 360,330 Cr, and the L destroyer average from 14,823,980 to
  14,106,378 Cr. The other nine prices rise by 10%. The "Player" build recipe
  is the standard recipe turned into raw materials, with the same 15% extra as
  the Mk2 ships. The "Player" recipes of the S fighter 01 and the L destroyer
  rise the most, about 2.4 times on energy cells. Not yet tested in game.
- The three S ships now have the Player Shipyard maker race. Before, they had
  none.
- Old saves: ships already built are expected to take the new hull, cargo and
  modifiers on load. Not yet tested in game.
- Player Shipyard needs its unpublished assets and English text to work fully.
  DLC Patches lacks one patch file, the Pirate story patch. See "What is not in
  this repository".
- DLC Patches: not yet tested in game. Check the cargo types on the 56 hulls,
  the Erlking and yacht slots, and the Player Shipyard game starts.
- DLC Patches: the blueprint grant on load is not yet tested. On an old save, the
  gatling turret blueprint should appear once. It should not appear again on the
  next load.
- Ventures: nothing in the Ventures part is tested in game. Check the four ships, the five items, the nine blueprints, the owner change to player and the "Player" recipes.
- Ventures: it is not confirmed whether the player's wharf lists the tier ships, or pre-selects their loadout. Whether the loadout can be changed is not confirmed either.
- Ventures: the Yasur and the laser may show a missing icon. No icon entries were added for them.
- Ventures: the base Yasur is expected to have no default loadout. Not yet confirmed.
- Ventures: the Yasur has no liquid or solid cargo. This is by choice.
- Ventures: the items are stronger than the items they are priced against. This is to be judged in the playtest.
- Ventures: how hard the laser hits hulls is not confirmed. Its figures are read from the game files and not yet measured.
- Ventures: removing DLC Patches hides the Ventures wares again. Ships already built stay in the save. Not yet tested.
- Ventures: the game loads the Ventures extension only when its online check succeeds. In testing, the extension was installed but not loaded. Without it, DLC Patches should still load and its other content should work. The Ventures changes should then match nothing. This is expected from the guards. It is not yet tested in game, and whether the log shows errors for the missing Ventures wares is not yet known.
- Ventures: loading, without the Ventures extension loaded, a save that contains Yasur ships built through this mod is not yet tested.
- DLC Patches: the yacht keeps its default loadout, because its macro is held
  back. Normal medium weapons still do not fit its two main weapon slots. The
  yacht weapon test decides whether they can. If they cannot, custom yacht
  weapons would be a later task.
- DLC Patches versions 7 and 8: the gear and slot changes in "Gear for each ship class"
  are not yet tested in game. Check the gear lists in the ship configuration.
  Check the look of normal turrets in the yacht's hatches, and of the yacht
  turret on other M ships. Check that the engines and shields on the yacht,
  Envoy, Cypher and racers keep the ship's own engine flames and animations.
  Check that mandatory slots still cannot be left empty.
- DLC Patches version 8: the eight Terran S and M weapons are not yet tested in
  game. Check that they appear in the S and M ship weapon slots that take the
  Terran lasers, and that no Khaak ship and no older Xenon ship offers them.
  Check their
  models, mounting, muzzle and firing on the ships that now take them. Check
  the compatibility label and the equipment screen label. NPC ships may now
  fit them. This is not yet checked.
- DLC Patches version 9: the fit, model and firing of the Gamma HEPT plasma
  gun are not yet tested in game.
  Check that it appears in the S ship weapon slots that take the Terran
  lasers, on the Xperimental shuttle and on other S ships, and that no Xenon
  or Khaak ship offers it, except the Xenon heavy fighter (version 12). Check
  its model, mounting and firing on the hulls
  that now take it. The game files tag the gun `missiononly`. A playtest on
  2026-12-02 found it on sale at a Terran equipment dock. Its Terran ownership
  is the game's own. Whether NPC ships may fit it is not yet checked.
- DLC Patches: the tag `allowloadoutoverride` on the yacht and the four racers is
  not yet tested in game. The files do not show whether it also changes the
  loadout of yachts and racers that story scripts or NPC factions create. The same
  tag on the Xenon B and PE is in the version 16 bullet.
- DLC Patches: the Envoy Pack patches are expected to do nothing without the
  Envoy Pack. The log may show an error instead. Not yet tested in game.
- DLC Patches: opening a slot does not make the gear obtainable. Whether the
  factions' docks stock the opened gear is not yet confirmed in game, except
  the Gamma HEPT, seen on sale at a Terran equipment dock.
- DLC Patches version 10: the Xenon P fighter and the Xenon miner take the
  advanced medium shields. This is the first patch of DLC Patches to a base-game
  file, and it is not yet tested in game. The P fighter and the miner cannot be captured according to the files, so no
  capture check applies. Their Astrid and Player Shipyard M01 shields are
  expected not to show (see the version 10 bullet above). Look in the
  game's debug log for errors that name the two ships.
- DLC Patches version 12: the four newer Xenon S and M ships take ordinary S and
  M gear. The heavy fighter does, in game (user report, 2026-12-02). The Xenon
  B was reported not to at that time (same date). Version 16 changed that, see its
  bullet. Listing is confirmed in game for the heavy fighter and the solid miner
  (see "Gear for each ship class"). Check on a captured heavy fighter or solid
  miner that the ordinary gear can be fitted, that it sits on the hull and fires
  correctly, and that the solid miner's mining slot takes the mining laser. Check
  the Terran S and M weapons and the Gamma HEPT on these ships.
  Check the log for errors that name these four ships. NPC Xenon heavy fighters
  and solid miners may now be generated with ordinary gear. That is accepted, but
  not yet seen in game. The corvettes are in the version 16 bullet.
- DLC Patches version 16: the Xenon B and PE carry the tag `allowloadoutoverride`.
  In game (user playtest, 2026-12-04), the tag lifts their fixed default loadout
  limit: the captured B and PE list ordinary gear, and presets work on both. The
  B's and PE's fit passed, and each survived a save and reload (user playtest,
  2026-12-04). Whether each ordinary item sits on the hull and fires correctly,
  and the Terran M weapons on the B and PE, are not yet tested in game.
  - NPC rule: if NPC B or PE ships show ordinary gear because of this tag, the tag
    is removed again. In game, NPC B and PE ships still carry Xenon gear only (user
    observation, 2026-12-04; spawn time not checked). None showed ordinary gear,
    so this rule has not been triggered so far. The ships seen may have spawned
    before version 16, and those keep their gear (see below). The rule
    for the heavy fighter and the solid miner does not
    change: the earlier acceptance stands. The slots opened in version 12 can also
    give NPC corvettes ordinary gear. To tell the causes apart, note the corvettes
    on version 15, or spawn them with the two tag lines removed, then check only
    corvettes spawned after version 16. Ships spawned earlier keep their gear, and
    removing the tag does not refit them.
  - Spawn sites: not yet tested in game, including story-mission and scenario
    spawns of the B and PE. A Timelines fleet battle takes the PE's
    default loadout by name. A crisis script spawns a claimable PE with no loadout
    of its own. Terran story waves create PEs at a fixed level. Their gear could
    change if the generator honours the tag. Check these if they can be reached.
  - Presets: work on the captured B and PE (user playtest, 2026-12-04). The single
    "Default" preset on B and PE becomes Empty, Low, Medium
    and High, as on the heavy fighter. A preset can replace Xenon gear, and there
    is no one-click restore of the Xenon default. Refitting Xenon gear then needs
    a dock that offers it, or the Xenon research blueprints.
  - Encyclopedia and ship comparison: the B and PE stats come from the best gear
    available, not from the default fit. This is display only.
  - Creative custom start: the game ignores the "no custom game start" tag in
    creative mode, so a creative start may offer B and PE with any gear. This is
    inferred from the game's interface code and not tested. Normal custom starts
    are not affected.
  - Removing the tag later leaves fitted gear in place. This is expected, not
    tested.
- DLC Patches version 15: the Sapporo's engine, L shield, M shield and M turret
  slots take ordinary L gear. This is inferred from the files and a fit
  simulation, and is not yet tested in game. Check the gear lists on a Sapporo
  and on a Mk2 Sapporo, that fitted items sit on the hull and fire correctly,
  that the main gun still offers only its own launcher, and that the log has no
  errors that name the Sapporo. Check whether the game accepts slots that are
  marked both `advanced` and `standard`. Some Xenon and Kha'ak items also match
  by tag. The equipment screen is expected to hide them, but generated NPC
  loadouts may not. Expected from the files, not tested. NPC generated loadouts
  may also choose the new gear. This is not yet checked.
- DLC Patches version 17: the Xenon H (`ship_xen_l_terraformer_01`) takes ordinary L and M
  gear in its engine, shield and turret slots. The playtest (user, 2026-12-04) showed:
  - The gear lists show ordinary gear, and Xenon gear still fits. So the game accepts the
    `advanced`, `standard` and `xenon` tags on one slot. Fitting, flying, firing, and save
    and reload pass. No clipping was reported.
  - Missile turrets fit, the missile capacity went up, and the turrets fired. The amount
    was not measured.
  - A Player Shipyard item and a Boron or Terran missile turret fit and work. Which Player
    Shipyard item was fitted was not reported.
  - NPC Xenon H ships had Xenon gear only.
  - After the playtest, the debug log was read. Only file-signature notices name the H.
    No DLC Patches error was found.
  - Regression checks passed: the heavy fighter, the solid miner, the B and the PE still
    take ordinary gear, and other Xenon ships take Xenon gear only. An owned H loads and
    flies.

  Not yet tested in game: the per-list counts, whether the Kha'ak items are hidden on the
  equipment screen, whether NPC generated loadouts use the matching Kha'ak items, story and
  Timelines spawns, the amount of missiles the H can carry, and whether the models sit correctly
  on the hull.
- Player Shipyard: the medium laser turret's Argon model is not yet checked in
  game. In an existing save, the large-ship version is expected to show the Argon
  model after the update. Its ware id does not change. Its name changed in version 14, see the changelog. Not yet tested.
- DLC Patches: the cargo on Player Shipyard Mk2 ships is not yet tested in game.
- Player Shipyard version 15: the M Mk6 shields are not yet tested in game.
  Check their stats, their Nanite Production III gate, both build methods and
  their fit on the ships of each M version. Check the Mk5 icon and the names
  in the equipment screen.
- Player Shipyard version 16: the mod's own yacht shield, the Astrid M Shield
  Generator, is removed, with its macro, icon and text entries. Use the game's
  Astrid shield instead. Not yet tested in game.
  - The game's Astrid shield has the same name as the removed shield, "Astrid M
    Shield Generator". Its price is about 75,000 Cr. The removed shield cost
    about 970,000 Cr. Check the price when you look for it.
  - By a file simulation, the game's Astrid shield fits 50 of the 52 M ship hulls
    that have M shield slots, from DLC Patches version 12. The two it does not
    fit are the two Khaak fighters.
  - The points below are inferred from the files and are not tested in game.
    Ships in old saves that carry the removed shield may show an empty shield
    slot. On the yacht that slot is mandatory, so the ship configuration asks for
    a shield. Refit those ships on version 15 before you update, if you can.
    Then save and update.
  - NPC Terran and Pioneer medium ships may also carry the removed shield,
    because the game could choose it for them. Their factions' stock may hold it
    too. Those ships may show empty shield slots after the update.
  - A blueprint of the removed shield that you hold, for example from the Cheats
    blueprint option, is expected to be dropped.
  - The debug log may show errors that name the removed macro,
    `shield_pla_m_yacht_01_mk1_macro`, or its text entries.
- Player Shipyard version 18: the mod's own yacht engine, the Astrid M Engine
  (`engine_pla_m_yacht_01_mk1`), is removed, with its macro, icon and text
  entries. Use the game's Astrid engine instead. Not yet tested in game.
  - The game's Astrid engine is stronger: forward thrust 2415, against 1727.52
    for the removed engine. Its blueprint comes with the Pirate DLC's Astrid
    story, and this mod adds none. Until the story grants it, the player may
    have no way to get the Astrid engine. Not yet confirmed in game.
  - Ships in old saves that carry the removed engine may show an empty engine
    slot. Engines held as station stock or as a blueprint are expected to be
    dropped. The debug log may show errors that name the removed macro,
    `engine_pla_m_yacht_01_mk1_macro`, or its text entries.
  - NPC Terran and Pioneer M ships may also carry the removed engine, because
    the game could choose it for them. Their factions' stock may hold it too.
    Those ships may show empty engine slots after the update.
  - Refit your own ships that carry the removed engine before you update, if
    you can. Then save and update.
- Timelines ships (version 13): not yet tested in game. Check that the ships
  have no owner, that their blueprints come through normal Timelines play, the
  builds (two of one racer, or two Dart or two Xperimental Shuttles, in one
  order), the flight, and whether the ships appear in custom game starts.
- Timelines is now a required dependency of DLC Patches and Player Shipyard.
  Without it, the game should refuse both mods. Not yet tested.
- Version 13 gives the Timelines ships no owner, so no faction is expected to
  sell them, and no NPC yard is expected to list them. The earlier note about
  the racers and the Sapporo being listed at NPC yards no longer applies.
- The first-load blueprint notification lists at most 12 entries, so not all
  granted blueprints may be named. From version 13 DLC Patches no longer grants
  the Timelines blueprints, except the Mk1 racing engine of the Dart. That engine
  may appear once the Dart blueprint is owned. Not yet confirmed in game.
- The Mk2 Sapporo and Odachi have the standard and the Player build recipes. They
  do not have the Terran build recipe that the Timelines DLC gives the Sapporo
  and the Odachi.
- One missile slot of the Xperimental Shuttle has no item among the blueprints
  that versions 3 to 12 granted that fits it. The slot is not mandatory. Whether
  a blueprint from normal Timelines play fits it is not yet checked.
- The profile flag from the Xperimental Shuttle blueprint is inferred from the
  game scripts. See "Profile flag". Not yet tested in game.
- Mk2 ships are not yet tested in game. Check that the blueprints appear at
  the right research, that both build methods work, and that the stats rise by
  about 15%.
- The 15% is worked out from the game's values. The lower mass and drag may
  also change handling, docking and collisions. Not yet confirmed.
- A Mk2 blueprint that you get by a cheat or a save edit can be built without
  research, because the build recipes have no research. This is accepted.
- Four Mk2 ships from the Terran DLC, and the XL ship build module, use texture
  paths that were not in the game files used to check the mod. They may show a
  placeholder icon.
- Some screens may still show the name of the standard ship. This is not yet
  confirmed in game.
- The XL ship build module's "Player" recipe uses more raw material than the L
  build module's. The L module's recipe comes from an earlier task and is not
  changed.
- If a game update adds or removes ships, run the Mk2 script again and check
  the Mk2 names.
- The nanite research tree change (version 8) is not tested in game. Custom
  Game Start and the Research menu should open, and existing saves should keep
  their research. Another installed mod that adds research with the same tree
  shape can still break both menus. The log then shows an error at
  `customgame.lua:4817` or `menu_research.lua:172`.
- The nanite and raw production modules are not yet tested in game. First,
  check that a Mk2 module and a raw module really produce on a player station.
  If they do not, set the constant `PRODUCTION_TAGS` in the generator to an
  empty string, then run the generator again. This fallback is not yet tested.
- Some cycle times are not whole seconds. For example, the Mk4 energy cell
  module takes 7.5 seconds and the Mk4 hull part module takes 112.5 seconds.
  Not yet confirmed in game.
- Not yet confirmed in game: the faster and raw modules stay out of the
  "Preferred build method" list.
- The icons of the eight Terran production modules are not confirmed. Their
  textures were not in the game files used to check the mod.
- The raw recipes for some food and drug products cost less in credits than
  buying their standard inputs. Some raw recipes for high-tech products cost
  more than the product is worth. These follow the game's own price ratios.
  They are not balanced. A later task can tune them.
- The 227 new modules add 227 entries to the build menu.
- The equipment gate (the 20 Nanite-tier items cannot be built or fitted before
  their research) is not yet confirmed in game.
- Player Shipyard version 19 and DLC Patches version 14 are not yet tested in game.
  That covers the owner change, the grants on load and the L Mk2 and Mk3 shield gate.
- Player Shipyard version 4 needs the Boron DLC. Without it, the game should
  refuse the mod. Not yet tested.
- New games only. Stations built with the 30 nanite modules of version 3 may
  lose them, and their blueprints no longer exist. Not yet tested.
- A future game or DLC update may change the production recipes. Then the
  generator may stop with an error until it is updated for the new form.
- Old saves: the research appears when the game loads. Blueprints you already
  own for the Nanite-tier items cannot be built or fitted until the matching
  project is done. Items already fitted are not affected. Faster module
  versions are added for the modules you own, as each tier is researched.
- The owner of these items is the player only, so NPC factions are expected not to
  fit them. This follows from the owner setting and is not yet confirmed in game.
- Fleet Tools: the game may report an unnamed fleet as an empty name, or as a
  default name such as "Fleet N". The script assumes an empty name. If the game
  reports a default name, a cleared name is not named again. Not yet confirmed
  in game.
- Fleet Tools: adopting names from the older version needs an exact text match.
  If the game stores a name in another form, an older fleet counts as yours.
  Not yet confirmed in game.
- Fleet Tools: subordinates of an Expert commander trade at Expert range. Not
  yet confirmed in game.
- Fleet Tools: a 4-star pilot is expected to meet the Expert skill gate. Not yet
  confirmed in game.
- Fleet Tools: when a commander is destroyed and its fleet is handed on, an
  assisting ship may use the x1 range until its assist order restarts. Not yet
  confirmed in game.
- Fleet Tools: 4 and 5 star searches cover many sectors. Their processing cost
  is not measured.
- Fleet Tools: NPC traders that use the basket may now buy mined wares from
  player hubs. Not yet confirmed in game.
- Fleet Tools: the Expert order uses the Advanced order icon.
- Fleet Tools: old saves with running Expert or Basic orders are not yet tested.
  Saves from before vanilla script version 7 may have their range cut to the
  stars once. Not yet confirmed in game.
- Fleet Tools: where the fleet debug files are written, and how often, is not
  yet confirmed in game.
- Cheats: the `cleanup` option destroys all player boarding pods, including
  any that are in use.
- Cheats: the starting blueprints option names wares from the Terran DLC and
  from Player Shipyard. The Terran DLC is not declared as a dependency. Player
  Shipyard is declared as optional. What the game does with a missing ware is
  not yet confirmed.
- Cheats: the anomaly search uses one macro, `macro.wormhole_v1_macro`. It may
  miss some anomalies.
- Cheats: the two achievement stats rise by 20 when a save starts. Whether this
  happens once per save, and not on every load, is not yet confirmed.
- Cheats: Spawn Ship does not spawn while you are in a spacesuit in space. Walking
  on a station spawns near that station instead. Not yet confirmed in game.
- Cheats: Spawn Ship does not set the crew. Each ship gets the game's default
  crew. Whether that crew is full is not yet confirmed.
- Cheats: Spawn Ship may not give Xenon and Kha'ak ships a pilot or crew. Their
  macros may have no crew slots. Not yet confirmed in game.
- Cheats: Spawn Ship gives Argon gear to a ship with no known maker race. A
  ship from another mod with a race the script does not know also gets Argon
  gear, and that gear may not fit. A mod race that needs a DLC that is not
  installed may also log an error in the game. Not yet confirmed in game.

## Changelog

### 2026-12-10: Satellite Grid 9: next sector for default-behaviour orders (not tested in game)

- Satellite Grid is now version 9. No other mod changes.
- Fixed: with "Continue to next sector" on, a default-behaviour grid order with a
  complete grid did not move on, and no message showed. Now the ship moves on.
  Queued orders take the same path. See "Satellite Grid next sector".
- New: the move changes the order's sector, and the order restarts there. The
  "started exploring" and "finished exploring" lines show again for the new
  sector.
- New: message 206 shows in the logbook when the ship arrives in the new sector.
- New: if the game refuses the change, message 209 shows once per order, in the
  logbook and on the screen. The ship stays and checks again in 1 to 2 hours.
- New: at most five failed moves per check cycle, 15 to 25 seconds apart.
- Changed: "Print debug output" is visible in Satellite Grid orders. It was
  marked advanced, so it was hidden in the release game.
- Changed: lists left by version 7 are cleared the first time a version 9 pass
  starts.
- Upgrade: a grid order given with version 8 is expected to use the version 9
  script after the mod is updated. This is not tested. A save made with version 8 in
  the middle of a move-on is not tested either. Do not run a version 9 order on
  version 8.
- Not tested in game. See "Known limitations".

### 2026-12-09: Loot and Salvage 6: Abandoned Ship Explorer accepted marine races (not tested in game)

- Loot and Salvage is now version 6. The Abandoned Ship Explorer is version 3.
- New: six options, "Accept Argon marines?", "Accept Boron marines?",
  "Accept Paranid marines?", "Accept Split marines?", "Accept Teladi marines?"
  and "Accept Terran marines?". All are on by default. With some of them off,
  restock buys marines only from the races that are on. All on or all off buys
  any race, as before. See "Accepted races".
- Fixed: in the first build the six options were marked advanced, so they were hidden in the normal order dialog. They now show as normal rows under "Max price per restock".
- New message 125: no station has marines of the accepted races. It shows in
  place of 112 when some races are off.
- New debug lines show the accepted races, the crew of each race at each
  station, and the races on board after each restock. The option that shows them is not reachable in the release game (see "Known limitations").
- Upgrade: an order saved before version 6 accepts every race.
- Not tested in game. See "Known limitations".

### 2026-12-09: Satellite Grid 8: Auto restock switch (playtested in game)

- Satellite Grid is now version 8. No other mod changes.
- New: "Auto restock" in the grid order (on by default). With it off, the ship
  never buys satellites. When it runs out, it shows one message (help and
  logbook), stays in its sector, and checks again every 1 to 2 hours. See
  "Satellite Grid restock".
- Changed: with Auto restock off, the ship does not move to another sector
  while it is empty, even with "Continue to next sector" on.
- Changed: "Most satellites per restock" applies only when Auto restock is on.
- Changed: cancelling an order no longer clears the sector lists. They are
  cleared when the next grid order starts.
- Fixed: a new grid order shows its once-only messages again. They were not
  reset when an order was cancelled.
- Fixed: the sector lists and once-only messages are no longer cleared when a
  restock interrupts the order.
- Upgrade: an order saved with version 7 gets Auto restock on and keeps
  restocking as before. There is no way back to version 7 for a running order.
- Playtested in game on 2026-12-09: all 12 steps passed. The debug log was not reachable, so the steps were judged by what the ship did. See "Known limitations" for what is still open.

### 2026-12-05: Satellite Grid 7: next sector, restock cap and automatic radius (not tested in game)

- Satellite Grid is now version 7. No other mod changes.
- New: "Automatic grid radius" (on by default). The grid follows the size of the
  sector core. See "Satellite Grid order options".
- New: "Grid radius (if not automatic)". This radius is used exactly when the
  automatic radius is off.
- Fixed: the old automatic rule used the core diameter as if it were the radius.
- Fixed: satellites could be placed past the radius. Each slot is now worked out
  from its own ring and step. A slot past the radius (plus 1 km) is skipped.
  Not yet confirmed in game.
- New: "Most satellites per restock". The range is 0 to 100, in steps of 5. 0 means
  no limit.
- New: "Continue to next sector" (off by default). When the sector has a complete
  grid, the ship moves to the nearest known sector without one. It writes a
  logbook line for each move, and one line when no sector is left. See
  "Satellite Grid next sector".
- New: you can change the sector while the order runs. The ship then starts a new
  pass in that sector.
- Changed: a slot that cannot be reached is skipped, and the rest are placed. The
  pass stops after five failed moves in a row.
- Upgrade: an order saved with version 6 gets the new options with their default
  values. An old order that used a 300 km radius turns the automatic radius on.
  There is no way back to version 6 for a running order.
- Not playtested. See "Known limitations".

### 2026-12-04: README: Xenon H tested in game

- No mod version changes. DLC Patches stays at version 18. The playtest ran on
  version 17; version 18 does not change the H.
- Confirmed in game (user playtest):
  - The Xenon H (`ship_xen_l_terraformer_01`) lists ordinary gear, and Xenon gear still
    fits. So the game accepts the `advanced`, `standard` and `xenon` tags on one slot.
  - Fitting, flying, firing, and save and reload pass. No clipping was reported.
  - Missile turrets fit the M turret slots. The H's missile capacity went up, it took
    missiles, and the turrets fired.
  - A Player Shipyard item and a Boron or Terran missile turret fit and work.
  - Regression: the heavy fighter, the solid miner, the B and the PE still take ordinary
    gear. Other Xenon ships take Xenon gear only. An owned H loads and flies.
  - After the playtest, the debug log was read. Only file-signature notices name the H.
    No DLC Patches error was found.
- Still not tested in game:
  - The amount of missiles the H can carry.
  - The per-list counts, and whether the Kha'ak items are hidden on the equipment screen.
  - Which Player Shipyard item was fitted (not reported).
  - Whether NPC generated loadouts use the matching Kha'ak items.
  - Story and Timelines spawns. The playtest checked NPC Xenon H ships, which had Xenon
    gear only.
  - Whether the models sit correctly on the hull. No clipping reported is not a full check.

### 2026-12-04: Satellite Grid 6: Ultra Advanced Satellite (mk4) (not tested in game)

- Satellite Grid is now version 6.
- New: the Ultra Advanced Satellite (mk4). It has twice the radar range of
  the Super Advanced Satellite (mk3): 400 km, against 200 km. Its hull is 600,
  against 300.
- Price: 160,000 to 208,090, average 184,430. The mk3 average is 92,215.
- Build recipe (default method): 20 advanced electronics, 40 energy cells and
  20 scanning arrays, 60 seconds. Xenon recipe: 40 energy cells and 20 silicon,
  60 seconds.
- Player Shipyard is now version 20. It adds a "Player" method: 266 energy
  cells, 8 helium, 34 methane, 166 ore and 194 silicon, 60 seconds.
- DLC Patches is now version 18. It adds a Terran method: 14 computronic
  substrate, 100 energy cells, 100 metallic microlattice and 20 silicon
  carbide, 60 seconds.
- Cheats stays at version 7. See the Cheats 7 entry below.
- The mk4 is in the NPC loadout rules like the mk3, with weight 1 for fighting
  on small ships and for building.
- The grid order takes a satellite type from 1 to 4. The default stays 3.
- The blueprint comes the same way as the mk3: through the Cheat Script
  blueprint option. Not tested in game. A faction representative sale is not
  confirmed.
- Save note: adding the mod to an old save is expected to be safe. Old orders
  keep their satellite type. Removing Satellite Grid after mk4s are deployed or
  carried leaves them with missing macros, as with mk3.

### 2026-12-04: Cheats 7: Spawn Ship order (not tested in game)

- Cheats is now version 7.
- The Cheat Script satellite option now goes from 1 to 4. The default is still 3.
- New: the Spawn Ship order, "[VASS] Spawn Ship". Set it as a ship's default
  behaviour, pick a ship and a count, and choose Confirm. It spawns up to 10
  player-owned ships next to the ship you fly. See "Spawn Ship order".
- Save note: this is a new order. The Cheat Script order is unchanged, so old
  saves and the Cheat Script order work as before. Ships from another mod need
  that mod to load.
- Not tested in game. See "Not yet tested in game" and "Known limitations".

### 2026-12-04: README: Xenon B and PE tested in game

- No mod version changes. DLC Patches stays at version 17.
- A code comment in DLC Patches (`wares.xml`) now says the tag lifts the limit.
  The comment has no game effect.
- Confirmed in game (user playtest):
  - The captured Xenon B (`ship_xen_m_corvette_01`) and PE (`ship_xen_m_corvette_02`)
    list ordinary gear.
  - Presets work on both.
  - Fitting ordinary gear, saving and reloading pass on the B and on the PE.
  - The solid miner lists ordinary gear.
  - The heavy fighter still lists ordinary gear. The racers and the yacht behave
    as before.
- Still not tested in game:
  - Story-mission and scenario spawns of the B and PE.
  - The solid miner's fit, including the mining laser, and anything else the
    README marks as not yet tested.
- NPC B and PE ships still carry Xenon gear only. The undo rule for the tag was
  not triggered.

### 2026-12-04: DLC Patches 17: Xenon H takes ordinary gear (not tested in game)

- DLC Patches is now version 17.
- Changed: the 44 gear slots of the Xenon H (`ship_xen_l_terraformer_01`) also take gear
  tagged `advanced` and `standard`. The slots keep the `xenon` tag, so Xenon gear still
  fits. No ware, stat or model changes.
- Why: the Xenon H can be captured, but it took only Xenon gear. Most ordinary large gear
  is tagged `standard`. The tags follow the Sapporo change in version 15.
- New: ordinary engines, L and M shields, and L and M turrets fit the H, as listed under
  "Gear for each ship class". Missile turrets fit its M turret slots. Each missile turret
  has its own ammo storage. The hull adds none.
- Not changed: the blueprints, the H's weapons (it has no weapon slot), and the other
  Xenon ships.
- Save note (expected from the files, not confirmed): the slot tags are read when the game
  loads. A captured H should then show the new lists, and gear already fitted is kept.
  NPC and story Xenon H ships, including the Timelines scenario ships, may also spawn with
  ordinary gear. This is accepted.
- Not yet playtested. See "Known limitations".

### 2026-12-02: DLC Patches 16: Xenon B and PE take ordinary gear (not tested in game)

- DLC Patches is now version 16.
- Changed: the Xenon B (`ship_xen_m_corvette_01`) and PE (`ship_xen_m_corvette_02`)
  carry the ware tag `allowloadoutoverride`, next to `nocustomgamestart ship`.
- Why: their macros have a fixed default loadout. The files suggest that this
  limits the equipment screen to that loadout (inferred), so the slots opened in
  version 12 may not show. The user reported on 2026-12-02 that the B does not take
  ordinary gear; the user did not say what the list showed. The heavy fighter,
  which has no fixed loadout, works.
- Not proven: that the tag lifts the limit. Not tested in game.
- Not changed: the macros and their default loadouts, the Xenon heavy fighter,
  the solid miner, and the Xenon P fighter and miner. The P fighter and miner also
  have a fixed loadout and are not tagged, so the shields opened in version 10 are
  not expected to show on them.
- Save note (inferred from the files, not tested): the tag is read from the game
  data on load, so a save with a captured B or PE may change too. Gear already
  fitted is kept.
- Not yet playtested. See "Known limitations" for the NPC rule, the presets and
  the creative custom start.

### 2026-12-02: Loot and Salvage 5: marine claims take a few seconds

- Loot and Salvage is now version 5.
- Changed: your marines still do not fly to an abandoned ship or attach to it.
  The claim now waits first: about 1 second for a ship near you, and 1 to 3
  seconds for a ship far away. A claim near you takes about 3 seconds in all.
  A claim far away takes 2 to 6 seconds.
- Changed: a claim runs once. The boarding pod is removed afterwards, also when
  the marine joins the crew, when the marine is taken prisoner, and when the
  target is lost. A marine still in the pod is lost with it.
- Changed: if the claim script is cut off after the claim, the mod tries to
  complete it. Not yet tested, and only when the marine is then the target's
  pilot. The hull and equipment damage to the claimed ship, the ships-claimed
  statistic, the marine's experience and the claim message are skipped, and the
  boarding pod is removed. If the claim script is cut off before the claim, the
  pod and the marine are lost, and the ship stays ownerless.
- New: a claim trace for testing. It is off by default. See "Debug output".
- Not changed: NPC marines, the Lockbox Collector and the Abandoned Ship
  Explorer.
- Fix attempt for a reported problem: sometimes the captain was not recognised
  after a claim, and a boarding pod was left behind. The cause is not proven.
- Save note: a save made during a claim may resume differently. Expected from
  the code, not tested. See "Saves".
- Not yet playtested. The waits and the guards come from the scripts, not from
  the game.

### 2026-12-02: DLC Patches 15: Sapporo takes ordinary L gear

- DLC Patches is now version 15.
- Changed: the Sapporo's four engine, two L shield, eight M shield and eight M
  turret slots also take ordinary L-ship equipment. The Mk2 Sapporo is included.
  Only hittable M shields and M turrets fit.
- Not changed: the main gun stays the Sapporo's own. Unhittable M gear, mining
  turrets and ship-specific gear still do not fit.
- Fitting does not grant blueprints. Gear is obtained as before.
- Save note: the change is additive, and a Sapporo keeps the gear it has.
  Existing Sapporos are expected to show the new lists after load. If the change
  is removed later, the fate of ordinary gear fitted to a Sapporo is not known.
  Expected from the files, not tested.
- Not yet playtested. The fit lists come from the files and a fit simulation,
  not from the game.

### 2026-12-02: Player Shipyard 19 and DLC Patches 14: PLA and Ventures items player-only

- Player Shipyard is now version 19. DLC Patches is now version 14.
- Changed: 18 Player Shipyard engines and shields no longer have the Terran or Pioneer
  owner. They are owned by the player only. They are the S and M engines and shields
  from Mk4 on, the L engines Mk2 and Mk3, and the L shields Mk4 to Mk6. Terran and
  Pioneer representatives and NPC ships are not expected to have them.
- Changed: the nine Ventures wares (four ships and five pieces of equipment) belonged
  to Argon. They are now owned by the player only.
- Changed: the 20 Nanite-tier items are granted by research, also in existing saves.
  - Nanite Production I: 10 blueprints. The S and M Mk4 engines and shields, the L Mk2
    engine, and the L Mk2, Mk3 and Mk4 shields.
  - Nanite Production II: 6 blueprints. The S Mk5 engine, the Mk5 shields (S, M and L),
    and the L Mk3 engine.
  - Nanite Production III: 4 blueprints. The Mk6 shields (S, both M versions and L).
- Changed: the L Mk2 and Mk3 shields need Nanite Production I before they can be built
  or fitted. Their blueprints come with that research.
- Changed: the start grant no longer includes the L Mk2 and Mk3 shields. It is now the
  S and M Mk1 to Mk3 shields and the L Mk1 shield.
- Changed: on load, the 18 items are removed from the Terran and Pioneer station-equipment
  lists stored in older saves. New Terran and Pioneer stations are expected not to get
  them. Existing stations and ships keep what they have.
- Unchanged: the Split bomber is still sold as before.
- Save note: held blueprints, fitted items, stock and ships keep what they have. Nothing
  is refitted. An old save that has the research gets the missing blueprints on load,
  and a second load adds none. An old save without the research keeps any L Mk2 and Mk3
  shield blueprints it holds, but cannot build or fit those shields until Nanite
  Production I is done. NPC ships that already carry these items keep them. Removing
  the mods later is expected to restore the NPC owners. The cleaned station lists stay
  cleaned in that save. Granted blueprints stay. The
  new blueprints may appear in one notification on first load. The 18 items are removed
  from the Terran and Pioneer station-equipment lists in old saves. The lists decide what
  equipment new stations are fitted with, so new stations are not fitted with them.
  Existing stations keep what is fitted. Expected from the files, not tested.
- Not yet playtested. The owner change, the grants and the build gate follow from the
  files and are not confirmed in game.

### 2026-11-28: DLC Patches 13: Timelines ships through normal play

- DLC Patches is now version 13.
- Changed: the eight Timelines ships no longer have an owner faction. Sapporo,
  Odachi, Cutlass, Xperimental Shuttle, Dart, Elite Sport, Theseus Sport and
  Kestrel Sport are ownerless again, as in the base game. No faction's
  representative is expected to sell their blueprints, and NPC yards are not
  expected to list them.
- Removed: DLC Patches no longer grants the Timelines blueprints on load,
  except the Mk1 racing engine below. In version 12 that was 39 blueprints: the
  8 ships and their 31 pieces of Timelines equipment. They come only through
  normal Timelines play: the scenario ratings, claiming and researching the
  abandoned ships, and the epilogue.
- Added: DLC Patches grants the Mk1 racing engine `engine_gen_s_racer_01_mk1`
  once the player owns the Dart blueprint. It is checked on load and when the
  Dart blueprint is added. Not yet tested in game.
- Kept: the one-ship build cap stays lifted for the Dart, the Xperimental
  Shuttle and the three sport racers. The eight ships stay eligible for a custom
  game start. Whether they still appear there now that they have no owner is
  not yet tested in game.
- Kept: the Pirate gatling turret blueprint and the Ventures grants are
  unchanged.
- Saves: existing saves keep the blueprints they already have. Saves are not
  otherwise changed.
- Not yet playtested.

### 2026-11-27: Player Shipyard: five PLA Mk1 copies of Xenon items

- Player Shipyard version 18 also adds five PLA Mk1 items. Each one has the
  values of a researchable Xenon item from the Xenon research. Ordinary S and M
  ships are meant to fit them:
  - PLA S Combat Engine Mk1 and PLA M Combat Engine Mk1: the S and M engines.
  - PLA S Needler Gun Mk1: a small gatling weapon.
  - PLA M Plasma Cutter Beam Mk1: a medium beam.
  - PLA M Needler Turret Mk1: an unhittable medium gatling turret, meant for
    the medium turret slots of M ships only.
- Prices are the Xenon prices. Build recipes are scaled from PLA items of the
  same size and kind, in proportion to the price. The two engines also have a
  "Player" recipe.
- The blueprints come with the Xenon research. Each copy is granted when you own
  the blueprint of its Xenon item. The game checks this at game start, on every
  load, when the research completes and when a blueprint is added. A new game
  does not grant them.
- Only you can own these items. No Terran or Pioneer representative sells them,
  and no NPC owns them.
- The two engines are Mk1. They are not gated by the Nanite research, and they
  sit outside the Mk4 to Mk6 engine line. The Xenon engines start their travel
  drive sooner and have more travel thrust than the PLA Mk4 engines.
- Save note (inferred from the files, not tested): the change is additive. No
  existing item changes. Removing Player Shipyard later deletes the copies
  fitted to ships.
- Not yet playtested.

### 2026-11-26: Player Shipyard Astrid engine removed

- Player Shipyard version 18 also removes the mod's own yacht engine, the Astrid
  M Engine (`engine_pla_m_yacht_01_mk1`), with its macro, icon and text entries.
  Use the game's own Astrid engine instead. It is stronger: forward thrust 2415,
  against 1727.52 for the removed engine.
- No blueprint is added. The game's Astrid engine comes with the Pirate DLC's
  Astrid story.
- Save note (inferred from the files, not tested): ships in an old save that
  carry the removed engine, including NPC Terran and Pioneer M ships, may load
  with an empty engine slot. See "Known limitations".
- Install note: if you update an installed copy by hand, delete the two old
  files named in "Removed files: Player Shipyard yacht engine".
- Not yet playtested.

### 2026-11-26: Xenon S/M hulls take ordinary equipment; PLA Mk1 items matched to Xenon

- DLC Patches is now version 12. Player Shipyard is now version 18.
- Changed: the four newer Xenon S and M ships, the heavy fighter, the two
  corvettes and the solid miner, take ordinary gear of their class: shields,
  engines, weapons and unhittable M turrets. The solid miner's mining slot takes
  ordinary mining lasers. Their Xenon gear still fits. The game's Astrid shield now also fits the two
  corvettes and the solid miner. Missile launchers, mining
  turrets, hittable shields and turrets, and the five older Xenon S and M ships
  are not changed. See "Gear for each ship class".
- Changed: the Terran S beam and gatling weapons and the Gamma HEPT plasma gun
  also fit the Xenon heavy fighter. The Terran M beam and gatling weapons also fit
  the two Xenon corvettes. The solid miner takes none of them. NPC Xenon ships of
  these four types may now be generated with ordinary gear. Kha'ak ships are
  unchanged.
- Changed: the Player Shipyard S Mk1 shield matches the researchable Xenon S
  shield (1,188 capacity, 99 recharge, 17.5 s delay), and the M01 Mk1 shield
  matches the researchable Xenon M shield (5,662 capacity, 178 recharge, 16 s
  delay). The S and M01 Mk2 to Mk6 shields are rescaled by the same change, so
  their prices and build recipes rise. The large-ship (hittable) M02 shield line
  keeps its values, except that its Mk1 hull is now 700, as on its Xenon twin.
- Changed: the Player Shipyard S laser, M laser, M mining laser and M laser
  turret take the Xenon values. The S laser and the M laser take the Xenon heat
  values, and the S laser and the M laser turret take the Xenon rotation
  values. The M laser turret loses its own reload line, so it is expected to fire faster,
  as the Xenon turret does (up to about 4 times). To be confirmed in game. The M
  mining laser takes
  the Xenon mining bullet, so it does 15 damage (was 25) and reaches 3,600 m
  (was 4,000 m). Their prices match the Xenon wares, and their build recipes are scaled
  with the price. The large-ship twin of the M laser turret takes the same price
  and recipe.
- Save notes (inferred from the files, not tested): fitted items take the new
  values when a save loads. Blueprint prices at Terran and Pioneer
  representatives rise. A build already queued at a player dock may still use
  the old recipe. If DLC Patches version 12 is removed later, ordinary gear left
  in the Xenon slots no longer fits there. What the game does with it is not
  known.
- Not yet playtested.

### 2026-11-26: Cheat Script order can be started again

- Cheats is now version 6.
- Fixed: the Cheat Script order could not be started since the 2026-11-24
  change. That change made it a run-once order. The game does not offer such
  an order as a default behaviour, and the ship's order queue has no way to
  add it.
- Changed: the Cheat Script order can be set as a ship's default behaviour
  again. It still runs once and ends. When the run ends, it removes itself as
  the default behaviour. See "Cheat Script order".
- Changed: the order now has a sync point at the end of its run. This should
  stop the game log from warning that the order has none. Not yet confirmed in
  game.
- Save note (inferred from the files, not tested): a ship that has the Cheat
  Script order as its default behaviour in an old save runs it once and then
  drops it.
- Not yet playtested.

### 2026-11-26: Fleet Tools trade log

- Fleet Tools stays version 3.
- New: a trade log for your own AutoTrade ships, station traders and the ships
  that assist them. It writes one line per completed trade to `trade_log.csv`.
  It writes only when X4 starts with the `-scriptlogfiles` option. See "Trade
  log" under "Fleet Tools trade range and fleets".
- Changed: the `aiscripts\order.trade.perform` script has one new block. The
  block only writes the log line.
- Not yet playtested.

### 2026-11-25: icon files without DOCTYPE, Satellite Grid order fix

- Satellite Grid is now version 5. Fleet Tools is now version 3. Loot and
  Salvage is now version 4. Player Shipyard is now version 17. DLC Patches is
  now version 11. Cheats is now version 5.
- Changed: the `libraries\icons.xml` file of each of the six mods no longer
  has a DOCTYPE line. The icon entries are unchanged.
- Fixed: the game no longer logs that the Satellite Grid order is infinite but
  has no sync point. The order still repeats every 1 to 2 hours until you
  cancel it.
- Not changed: the Cheat Script order still runs once and ends.
- Save note (inferred from the files, not tested): a Satellite Grid order that
  was already queued or running in an old save may still log the warning once.
  Cancel that order and give it again.
- Checked outside the game only. Not yet playtested.

### 2026-11-25: Player Shipyard Astrid shield removed, two Xenon ships

- Player Shipyard is now version 16. DLC Patches is now version 10.
- Removed: the Player Shipyard Astrid M Shield Generator
  (`shield_pla_m_yacht_01_mk1`), with its macro, icon and text entries. Use the
  game's own Astrid shield instead. Ships that carry the removed shield are not
  refitted automatically; see "Known limitations". Its blueprint comes from the
  Pirate DLC's Astrid story. This mod adds no blueprint. See "Player Shipyard".
- Changed: the Xenon P fighter and the Xenon miner take every shield tagged
  `advanced` in their two medium shield slots. Before, they took only the Xenon
  and Khaak medium shields. See "Gear for each ship class".
- Save note (inferred from the files, not tested): a ship in an old save that
  carries the removed shield, including NPC Terran and Pioneer M ships, may load
  with an empty shield slot. Refit your own ships on version 15 before you
  update, if you can. See "Known limitations".
- Install note: if you update an installed copy by hand, delete the two old
  files named in "Removed files: Player Shipyard yacht shield".
- Checked outside the game only. Not yet playtested.

### 2026-11-25: Xperimental plasma gun on S ships

- DLC Patches is now version 9.
- Changed: the Gamma HEPT plasma gun (`ARG S Gamma HEPT Mk1`), the
  Xperimental shuttle's gun, now fits every S ship weapon slot that takes the
  Terran lasers. Its stats, price, licence and ownership are unchanged, and
  nothing new is granted. Its blueprint was already granted. No Xenon or Khaak
  ship takes it. The Terran destroyer main battery, the Asgard's main beam and
  the Sapporo's launcher array stay ship-only. Not yet tested in game.
  See "DLC Patches".

### 2026-11-25: Terran S and M weapons on more ships, M shield Mk6

- DLC Patches is now version 8. Player Shipyard is now version 15. Cheats is
  now version 4.
- Changed: the eight Terran S and M beam and gatling weapons, Mk1 and Mk2, now
  fit every S or M ship weapon slot that takes the Terran lasers. Before, only
  the Terran ship slots with the high-power tag took them. Their stats, prices
  and ownership are unchanged, and no blueprint is granted. No Xenon or Khaak
  ship takes them. The ship-specific Terran main weapons are not changed yet.
  See "DLC Patches".
- New: a Mk6 M shield in both M versions, `shield_pla_m_standard_01_mk6` and
  `shield_pla_m_standard_02_mk6`. It needs Nanite Production III, like the S
  and L Mk6 shields. See "Player Shipyard".
- Changed: the starting blueprints option in Cheats also names the two M Mk6
  shields.
- Local-only files: the two M Mk6 macros, their icons and their text entries.
  See "What is not in this repository".
- Not yet tested in game: the fit and look of the eight weapons, and the M Mk6
  shields. See "Known limitations".
- Checked outside the game only. Not yet playtested.

### 2026-11-25: PLA weapon and turret names

- Player Shipyard is now version 14.
- Changed: the three PLA main weapons carry the player maker race. They are the
  S and M Impulse Projector and the M Mining Drill. The equipment screen lists
  them with the other player equipment, not under "generic".
- Changed: the nine PLA weapons and turrets have their own names and short
  descriptions. These are the nine items whose ids start with `weapon_pla_` or
  `turret_pla_`. The names reuse the game's own type names, such as Impulse
  Projector, by reference, so no game text is copied. The names are:
  - PLA S Impulse Projector Mk1
  - PLA M Impulse Projector Mk1
  - PLA M Mining Drill Mk1
  - PLA M Impulse Turret Mk1, for both medium laser turret versions
  - PLA M Positron Turret Mk1
  - PLA L Graviton Turret Mk1
  - PLA M Turret Mk1, for both yacht turret versions
- Stats, slots, prices and ware ids are unchanged.
- Old saves are expected to show the new names after loading. Not yet tested.
- The nine PLA macros and the text page that holds the new names are local-only
  files, so a clean clone does not have the new names. See "What is not in
  this repository".
- Checked outside the game only. Not yet playtested.

### 2026-11-24: Cheats equipment mods and run-once order

- Cheats is now version 3.
- Changed: all 85 craftable equipment mods in Cheats have fixed values and
  fixed extras. No value is random or a range now. Each value is at the best end
  of its 9.00 range. 37 mods changed. The three Timelines scenario mods are
  not changed. See "Cheats".
- Changed: 20 mods that used to pick their extras at random always give the
  same extras now.
- Changed: three engine extras are back to their 9.00 effects: boost
  acceleration on two boost thrust mods, and strafe acceleration on one forward
  thrust mod.
- Changed: penalties sit at their mildest end. Region damage reduction on the
  Mk1 and Mk2 mods is at its highest value. Radar visibility on the three radar
  cloak mods is at its most negative value.
- Changed: the Cheat Script order runs once and ends. It no longer repeats
  every 1 to 2 hours, and it can no longer be set as a default behaviour. Give
  the order again to run it again.
- Changed: the satellite type option (1, 2 or 3) is now passed to the satellite
  grid.
- Changed: beacons at anomalies and data vaults are placed within 15 km of the
  object. Each beacon is named only when it is created.
- Changed: the three blueprint options skip wares that the game marks as not
  for the player.
- Fixed: the order icon path is corrected. A duplicate search that did nothing
  and an empty achievement call are removed.
- Removed: `md\setup.xml`. It removed a condition from one of the game's own
  start-up cues. Cheats no longer changes that cue. When you update an
  installed copy by hand, delete the old file.
- Old saves: a ship that was running the old repeating order runs it once more
  after loading. Not yet tested in game.
- Checked outside the game only. Not yet playtested.

### 2026-11-24: class-wide gear and yacht weapon test

- DLC Patches is now version 7. Player Shipyard is now version 13.
- Changed: DLC Patches lists the Envoy Pack (`ego_dlc_mini_02`) as an optional
  dependency. Its patches are expected to do nothing without it.
- Changed: the Astrid yacht's engine, shield and turret, the Envoy engines and
  shield, the racing engines and shields and the Xperimental shield now fit the
  ships of their size. Their stats are unchanged. Xenon and Khaak ships do not
  take them.
- Changed: the Astrid yacht (engine, shield and turret slots), the Envoy and the
  Cypher (engine and shield slots) and the four racers (engine and shield slots)
  take the normal gear of their size. Mandatory slots stay mandatory.
- Changed: the yacht and the four racers have the ware tag
  `allowloadoutoverride`. It is expected to show the full equipment list, not
  only the default loadout.
- Changed: DLC Patches now also grants the blueprint of the general racing
  engine Mk1, `engine_gen_s_racer_01_mk1`, the fifth racing engine.
- Changed: the yacht engine and yacht shield patches are now installed. Two yacht
  patch files stay held back.
- Changed: the medium laser turret of Player Shipyard uses the Argon medium laser
  turret model, in its M-ship and large-ship versions. The stats are unchanged.
  The two macros are local-only files.
- New: `VS_YachtWeaponTest`, a test that lets normal medium weapons fit the
  yacht's two main weapon slots. It starts off and is not in the normal build.
  See "Yacht weapon test".
- Not changed: the yacht's two main weapons, the Manticore's turret slots,
  ship-specific main weapons, the Terran high-power S and M weapons, and the
  Ventures engine and laser, the Xperimental plasma gun and the Manticore scrap
  beam.
- Old saves: not yet tested in game.
- Checked outside the game only. Not yet playtested.
- Only the playtest can show: the look of normal turrets in the yacht's hatches
  and of the yacht turret on other ships; whether the patches for DLC
  sub-folders apply; and whether the `allowloadoutoverride` tag works.

### 2026-11-24: Player Shipyard ship rebalance

- Player Shipyard is now version 12.
- Changed: the hull of each of the 11 Player Shipyard ships is 1.1 times the
  hull of the Terran ship it is based on. This does not change handling.
- Changed: the L miners carry 51,300 cargo, up from 38,000. That is the Terran
  L miner value. Hangar and other storage values are unchanged.
- New: the 11 ships have the modifiers of their Terran originals. The three S
  ships and the frigate have lower weapon heat. The L miners and the destroyer
  have higher shield capacity. The frigate has prestige 15, and the four L ships
  have shield disruption 10. The hand-made destroyer has no weapon heat
  penalty. Its generated Mk2 version still has one.
- Changed: the price and the standard build recipe of each ship are 1.1 times
  the original's. Two prices fall: the S fighter 01 average goes from 385,380 to
  360,330 Cr, and the L destroyer average from 14,823,980 to 14,106,378 Cr. The
  other nine prices rise by 10%.
- Changed: the "Player" build recipe of each ship is the standard recipe turned
  into raw materials, with 15% extra, as for the Mk2 ships. The "Player" recipes
  of the S fighter 01 and the L destroyer rise the most, about 2.4 times on
  energy cells.
- Fixes: the three S ships now have the Player Shipyard maker race. They had none.
- Old saves: ships already built are expected to take the new hull, cargo and
  modifiers on load. Not yet tested in game.
- Checked outside the game only. Not yet playtested.

### 2026-11-24: Player Shipyard Mk1 to Mk3 shields

- Player Shipyard is now version 11. Version 10 was a local test build, so it
  is skipped.
- New: 12 shields of Mk1, Mk2 and Mk3 for the S, M and L sizes. The M size has
  two variants, which have the same capacity, recharge and delay.
- The Mk1 and Mk2 shields match the Xenon shields of their size. The Mk3 shield
  is the midpoint between the Xenon Mk2 and the Mk4 of its size.
- The new shields need no research. They are player-only.
- Changed: the recharge of the Mk4 to Mk6 shields is raised. The new recharge
  is 119, 175 and 272 for S; 238 and 326 for M (Mk4 and Mk5); and 662, 1007 and
  1397 for L. Their capacity is unchanged.
- Changed: the prices and build recipes of the Mk4 to Mk6 shields rise with
  the benefit.
- Old saves:
  - Fitted Mk4 to Mk6 shields are expected to take the new recharge on load.
  - The blueprint and market prices of the Mk4 to Mk6 shields rise. For
    example, the L Mk6 blueprint goes from about 13.5 million Cr to about
    19.6 million Cr.
  - The Mk1 to Mk3 blueprints are granted on the first load.
- None of this is tested in game. Check the grant, the fit on S, M and L
  slots, the names, icons and stats of the new shields, and the new recharge
  of Mk4 to Mk6.

### 2026-11-23: playtest fixes

- DLC Patches is now version 6. Player Shipyard is now version 9. Cheats is now
  version 2.
- DLC Patches: removed the unfinished Split XL battleship, named Python in game,
  and its main battery weapon. Its ship entries, text page, icon and model
  patches went with it. Its cargo patch stays, so the 56 DLC ship hulls with
  liquid and solid cargo are unchanged. The Split bomber and the Pirate gatling
  turret are unchanged.
- Fixes: the XEN L Graviton Turret in Player Shipyard was broken. Its macro
  pointed at a turret component that did not exist, which filled the log with
  errors. It now uses Egosoft's Xenon L turret model and bullet, like the M
  turrets. Damage per shot is the Xenon value, 2640. The broken copy had 3229.
  Turn speed, reload and hull values are still the mod's own. The macro file is
  not in this repository, so this fix is not in it either.
- Fixes: 22 station module build recipes showed a blank production method name.
  They now show "Player".
- Fixes, Cheats: the Mk1 travel start thrust engine
  (`mod_engine_travelstartthrust_01_mk1`) now sets boost acceleration to 1.2,
  the game's best value. The Mk1 travel release time engine
  (`mod_engine_travelreleasetime_01_mk1`) now sets strafe acceleration to 1.3,
  the game's best value. It used to carry 0.8, which would now be a penalty.
  Two bonus entries that the game no longer uses were removed.
- Fixes, Cheats: the beacons that the cheat script places at anomalies and data
  vaults now name their sector.
- None of this is tested in game.

### 2026-11-23: Player Shipyard research tree fix

- Player Shipyard is now version 8.
- Fixes: Custom Game Start failed to open with Player Shipyard enabled. The
  Research menu is expected to fail the same way.
- Cause: the nanite research hung off one of three vanilla research branches
  that the game merges, and the game's menu code cannot place it there.
- Nanite Production I no longer needs the Production Module research. It needs
  only the research module of the player headquarters. The three nanite
  projects have their own row in the research tree.
- Costs, times and unlocks are unchanged.
- Not yet tested in game.

### 2026-11-22: Ventures ships and equipment, Player recipes for Ventures wares

- DLC Patches is now version 5. The Ventures extension is optional. Without it loaded, the Ventures part adds nothing and the rest of DLC Patches still loads. Ventures changes are guarded so that they match nothing when Ventures is absent. Not yet tested in game.
- Version 4 of DLC Patches, which required the Ventures extension, was never published. In testing the game did not load Ventures, and DLC Patches did not load with it. Version 5 makes Ventures optional again.
- Player Shipyard is now version 7. The Ventures extension is optional for it.
- New: four Ventures ships can be built, with no build limit. They are the Yasur and its three tier variants, named Yasur Mk1, Mk2 and Mk3 in the game.
- New: five Ventures equipment items can be built. They are three shields, the laser and the engine. They are ordinary buildable equipment.
- New: nine Ventures blueprints are granted on a new game and on every load of a save in which Ventures is loaded. A save that already has some of them gets only the missing ones. A blueprint is never granted twice.
- The Ventures ships and equipment belong to the Argon faction. The five equipment items follow the prices and standard recipes of the same-mark vanilla items. They are stronger than those items, on purpose.
- New: "Player" build recipes from raw resources for the nine Ventures wares, in Player Shipyard.
- Not yet tested in game. See "Known limitations".

### 2026-11-22: Timelines ships in DLC Patches, two Mk2 ships in Player Shipyard

- DLC Patches is now version 3. Player Shipyard is now version 6. Both need the
  Timelines DLC. Without it, the game should refuse both mods. Not yet tested.
- New: eight Timelines ships can be built by the player, with no build limit.
  They are the Sapporo, Odachi, Cutlass, Xperimental Shuttle, Dart, Elite Sport,
  Theseus Sport and Kestrel Sport. They can appear in custom game starts.
- New: 38 blueprints for these ships and their own equipment are granted on a
  new game and on every load. A blueprint is never granted twice.
- New: the eight ships have owner factions. Five are Terran. Elite Sport is
  Argon, Theseus Sport is Paranid and Kestrel Sport is Teladi. No equipment
  changes owner.
- New: the Xperimental Shuttle blueprint sets a flag in your player profile.
  The flag is permanent and is not undone by removing the mod. See "DLC
  Patches".
- New: Mk2 versions of the Sapporo (L, unlocked by Nanite Production II) and the
  Odachi (M, unlocked by Nanite Production I). Player Shipyard now has 29 Mk2
  ships: 16 L, 12 XL and 1 M.
- Not yet tested in game. See "Known limitations".

### 2026-11-22: DLC Patches fixes after the 9.00 review

- DLC Patches is now version 2. Player Shipyard lists it as an optional
  dependency.
- New: liquid and solid cargo for 27 more DLC ship hulls. Their patch files were
  in the repository, but the build did not install them. In total, 56 DLC ship
  hulls take liquid and solid cargo. Player Shipyard Mk2 ships that use the same
  cargo modules also gain it.
- Erlking: its turret slots take standard turrets, as well as its own. Its
  medium and large slots take gun turrets only. Its shield and engine slots take
  standard XL shields and engines, as well as its own.
- Yacht: its second turret slot takes the yacht turret, like the other five. Its
  weapon slots take only the yacht's own weapon. Standard medium weapons and
  turrets do not fit it.
- The blueprint grant for the gatling turret runs on every load, not only on a
  new game. A blueprint the player already has is not granted again. Saves made
  before this version should get the grant on their next load.
- Removed patch lines that changed nothing, and one duplicate line. Removed a
  ship group name from two Split ships. The game does not define that group.
- Four yacht patch files are held back. See "DLC Patches".
- Not yet tested in game. See "Known limitations".

### 2026-11-22: Player Shipyard Mk2 ships and XL ship build module

- Player Shipyard is now version 5. It needs the same DLCs as version 4: Terran,
  Split, Pirate and Boron.
- New: Mk2 versions of 27 combat ships, 15 L and 12 XL. They come from the base
  game and the Boron, Split, Terran and Pirate DLCs. Each is named "<ship name>
  Mk2".
- Mk2 ships are estimated at about 15% better in hull, speed, acceleration and
  turning. Slots, weapons, crew, hangars and cargo are unchanged. Not yet
  measured in game.
- Mk2 ships cost 1.5 times the standard ship. Their build materials are 15%
  higher. They have a "Player" build recipe from raw resources.
- The Mk2 blueprint is granted when you own the standard ship's blueprint and
  have researched Nanite Production II (L ships) or III (XL ships). It also
  works in saves made before this version.
- NPC factions do not build or sell Mk2 ships, as far as the game files show.
  They are not in custom game starts.
- New: an XL ship build module with the Terran look. Its blueprint is given
  free when the game starts and when you load a game.
- The descriptions of Nanite Production II and III say which Mk2 ships they
  unlock.
- Not yet tested in game. See "Known limitations".

### 2026-11-22: Player Shipyard production modules for every product, raw production

- Player Shipyard is now version 4. It needs the Boron DLC, in addition to the
  Terran, Split and Pirate DLCs. New games only.
- The 30 nanite modules of the earlier version are removed. Stations that
  have them may lose them.
- Mk2, Mk3 and Mk4 versions now exist for every production module of the base
  game and the Boron, Split and Terran DLCs. Before, there were ten products.
  Each version keeps the model, maker race and name of its module. Speed is 2,
  4 and 8 times. The inputs per cycle are the same. Build cost is 2.2, 4.4 and
  8.8 times the standard module.
- The race recipes of the modules are kept. Teladi hull parts use teladianium,
  and the medical supply modules keep their race variants.
- New raw production modules, for example "Hull Part Production Raw". They
  make the product directly from raw resources, with 15% more raw material and
  the same cycle time and output. They cost 2.2 times the standard module to
  build. Nanite Production I unlocks them. 47 modules have one.
- The "Player" raw build recipe is on 56 more production modules, and on all
  new modules. The Boron ones need ice.
- A script writes the new module files from your own copy of the game. See
  "Install and build".

### 2026-11-22: Abandoned Ship Explorer marine restock

- The Abandoned Ship Explorer is now version 2. Loot and Salvage stays at
  version 3.
- Marine check: any marine counts, whatever its skill tier. Before, only one
  tier counted, so higher-tier marines did not count.
- Before it picks a target, the explorer looks for a free boarding pod slot. If
  there is none, it logs this in debug only. If no slot is free when a claim
  starts, it shows one message and skips that ship.
- New option "Restock marines?" (off by default). When the ship has no marines,
  it can buy marines at a station. Own stations come first and are free. Other
  stations cost an estimated 5,000 to 10,000 Cr per marine. The game charges
  once and refunds marines it could not add. The mod never moves money itself.
- New options "Max marines" (default 10) and "Max price per restock" (default
  100,000 Cr; 0 = never buy from other factions).
- Restock safeguards: a station that takes money without sending marines is
  skipped, and restocking stops for that order. A refit that is still running
  is cancelled after 30 minutes. Stations that do not accept the order are
  skipped.
- New messages 111, 112, 113 and 118, and a message when no boarding pod slot is
  free at a claim. Message 108 does not show straight after a restock stop.
- Old saves: running orders keep working. The new options take their defaults
  (off, 10 and 100,000 Cr). Not yet tested in game.
- Marine restock is not yet tested in game.

### 2026-11-21: Loot and Salvage capture rework and fixes

- Loot and Salvage is now version 3.
- Ships that NPCs own: crews bail out in checks every 5 to 10 seconds. More crew
  leave per check, scaled by the fight. Capital ships have no extra penalty, and
  their pilots bail out too. A pilot who stays may lose morale. The rules are
  described in "Loot and Salvage capture and collectors".
- Ships you own use the base game's bail rules.
- Story pilots are not scuttled, mandatory equipment is not destroyed, and crews
  of your own ships leave in spacesuits. These protections are back.
- Large ships can be hailed to surrender too.
- Your marines claim an abandoned ship at once, with a message. NPC marines work
  as before.
- Lockbox Collector: skips story, research, trap and mission crates, and collects
  special crates. It ends the order on an invalid or unreachable sector, and it
  does not restart as a standing order. It retries unreachable lockboxes at most
  every 5 minutes.
- Abandoned Ship Explorer is now version 1. It checks for marines first and shows
  one message. It uses only known sectors. It skips ships with a pilot or crew,
  docked ships and ships that cannot be captured. It goes to the nearest ship by
  gates, then by distance.
- Drops: where the game already drops rare mod parts, its chances apply, rolled
  once. The mod's own rare mod part drops are on small pirate, small civilian and
  medium civilian ships. Magnetic material and unstable crystals drop from
  lockboxes. Ships no longer roll a rare mod part twice.
- The drop file no longer has selectors that do not match in 9.00.
- Salvage: the objects recycled statistic counts only successful deliveries by
  your own ships.
- Debug output is off by default. All Loot and Salvage debug output is now behind
  a switch or an option. The bail and hail debug files moved from the
  `satellite_grid` folder to `loot_and_salvage`.
- The bail rules are now small patches to the game's file, not a full copy of a
  block of it.
- Old saves: running orders keep working. A save made in the middle of a marine
  claim or a scrap delivery may resume at a different step. Not yet tested in
  game.

### 2026-11-21: Fleet Tools trade range and fixes

- Fleet Tools is now version 2.
- Auto-trade range now depends on skill. The range is the stars of the better
  of pilot and trade manager, times 1 for Basic, 2 for Advanced and 4 for
  Expert. Under 1 star, the ship stays in its home sector.
- Basic ships now leave their sector when they have 1 star or more. Basic has
  no slider and always uses its maximum range.
- Advanced and Expert have a range slider up to their maximum. Orders saved
  before this change keep their stored range until you move the slider.
- Station-assigned traders keep the vanilla range.
- Expert is added to the vanilla trade lists. Subordinates of an Expert
  commander now trade instead of following it. Assist works with Expert again
  in 9.00.
- An Expert order no longer sends an "all trades done" message after each run.
  It undocks in the same way as Advanced.
- Expert is not offered for spacesuits.
- The Expert order icon path is fixed. The icon is the Advanced icon.
- Three more base-game hulls carry liquid and solid wares: the Argon XL carrier,
  the Teladi L container and the tugboat.
- Fleet debug output is off by default. It is switched by
  `md/FleetTools_Debug.xml`.
- Trade and mining fleets no longer overwrite a name you gave. A fleet with an
  empty name is named again.
- Old saves: Basic orders keep their range until they are reissued.

### 2026-11-21: Satellite Grid restock fix

- Satellite Grid is now version 4. Loot and Salvage is now version 2.
- The grid order from the menu now starts. Before this fix, the menu order
  could not start a grid.
- Restock is rewritten. When the ship runs out of satellites, it orders them
  at the nearest known station that can build them and has the resources. The
  amount is limited by the station's stock, the ship's free storage and your
  money. The ship flies to the station, docks and waits for the build. Then the
  grid carries on.
- If a station fails, the ship tries others, up to 5. After that it waits 30
  minutes before it starts again.
- Each restock problem is shown once, not on every retry.
- The "finished exploring" message now appears when the outer ring is done.
- The Super Advanced Satellite and the Advanced Resource Probe have their order
  icon again. Both have new descriptions. The probe's unused range setting is
  removed. The probe still does not wear out.
- The Super Advanced Satellite and the Advanced Resource Probe no longer have a
  closed-loop recipe. With Player Shipyard installed, they can be built from
  raw materials with its "Player" build method.
- Debug output is off by default. The Satellite Grid uses the "Print debug
  output" option in the grid order. Loot and Salvage's conversation debug is
  switched by `md/LootAndSalvage_Debug.xml`.
- Known limitation: if a station runs out of resources during the trip, the
  ship can wait docked there. Cancel its Equip order to move on. See "Known
  limitations".
- Old saves: a grid that was already running may restart once. Not yet tested
  in game.

### 2026-11-21: Player Shipyard nanite research

- Adds three research projects: Nanite Production I, II and III. They are done
  at the research module of the player headquarters, after the vanilla
  Production Module research. Each project needs the one before it. They can be
  selected in custom game starts.
- Each project unlocks faster versions of ten production modules: energy cells,
  refined metals, graphene, hull parts, microchips, quantum tubes, claytronics,
  computronic substrate, metallic microlattice and silicon carbide. The
  versions are Mk2 (2 times the speed), Mk3 (4 times) and Mk4 (8 times). They
  use the same inputs per cycle. They cost 2.2, 4.4 and 8.8 times the standard
  module to build.
- The faster modules have a raw-materials "Player" recipe, with about 15% more
  material.
- Mk4 to Mk6 engines and shields are gated by research. Nanite Production I
  unlocks the Mk4 engines and shields and the L Mk2 engine. II unlocks the Mk5
  engines and shields and the L Mk3 engine. III unlocks the Mk6 shields. The
  blueprints can still be bought. The items cannot be built or fitted until
  the research is done.
- The yacht engine and shield are not gated. NPC factions are not affected, as
  far as the game files show. This is not yet confirmed in game.
- Player Shipyard is now version 3.
- Old saves: the research appears, but blueprints you already own for Mk4 to
  Mk6 cannot be built or fitted until the matching project is done. Items
  already fitted are not affected.

### 2026-11-21: Player Shipyard engine and shield marks renumbered

- The custom engines and shields have new marks. The S combat engines are Mk4
  and Mk5. The M combat and M travel engines are Mk4. The L all-round engines
  are Mk2 and Mk3. The yacht engine stays Mk1.
- The custom shields are Mk4, Mk5 and Mk6 for S and L, and Mk4 and Mk5 for M.
  The yacht shield stays Mk1.
- Each new mark follows on from the Terran item it is based on, so the numbers
  continue the Terran series instead of starting again at Mk1.
- The ids of the renamed engines and shields changed to match. Mk6 is a new
  mark name in the mod's text.
- Player Shipyard is now version 2.
- Old saves: the engines and shields were renamed in version 2, so a save made
  before version 2 keeps none of them. Fitted ones are dropped, and their
  blueprints are gone. Start a new game to get the renamed items.

### 2026-11-21: Player Shipyard engine, shield and handling rebalance

- The 11 Player Shipyard ships are estimated at about 10% faster than the
  Terran ships they are based on. They turn and move sideways about 20%
  better. Sideways acceleration is about 10% better. The figures come from a
  model of the game's flight values. They are not yet confirmed in game.
- The mod's engines are about 9% stronger than the matching Terran mk3 engine.
  The S mk2, L mk2 and yacht engines have about 20% more thrust again. Their
  boost and travel values now come from the matching Terran engine.
- The M travel engine is compared with the Terran M travel engine. It is
  slower than a combat engine on top speed and boost, and faster on travel
  drive.
- The mod's shields are about 20% better than the Terran shield of the same
  size and mark. Some shields are much weaker than before, for example the S
  mk3 and yacht shields. The three L shields get the disruption stability of
  the Terran L shields.
- Engine and shield blueprints are no longer granted on a new game. Buy them
  from Terran and Pioneer faction representatives. Their prices rise with the
  benefit. Ships, modules, thrusters, turrets and weapons are still granted.
- Each custom engine and shield has a default recipe, which uses Terran
  intermediate goods, and a "Player" recipe, which uses raw materials and
  about 15% more material. Choose the "Player" build method in game to use the
  raw recipe.
- Start a new game to get the new blueprint rules. Existing saves keep the
  blueprints they already have. The new engine and shield blueprints are not
  added to them.

### 2026-11-21: Player Shipyard equipment fit and flight values

- The mod's S and M engines and six S and M shields now use Egosoft's generic
  9.00 equipment parts. They fit the S and M ships. They no longer fit Xenon,
  Kha'ak or XS drone slots.
- All seven mod engines get the 9.00 boost, travel effect, and braking and
  strafing settings. The five S and M engines also use the 9.00 boost effect.
- The 11 ships take the Terran ships' flight values: mass, inertia, drag,
  acceleration factors, jerk and steering. The seven S and M ships also get the
  9.00 engine glow setting. Hull, storage and hangar values are unchanged.
- The new game grants the Terran destroyer main battery and the S and L mk3
  shield blueprints. The Cheats start-blueprint option also adds the battery.
- Start a new game. Existing saves do not get the new blueprints. In an
  existing save, equipment on changed slots may be dropped.

### 2026-11-21: Player Shipyard ships use Terran models

- The 11 S, M and L ships now use the Terran DLC ship models. The extra engine
  mounts are gone.
- Removed the three XL ships, the XL engine and shield, and the two XL station
  modules.
- Removed all Xenon, Terraformer and Kha'ak content. The older Xenon ships and
  equipment that the mod used to unlock are locked again, as in the base game.
  Shields, turrets and weapons that use base-game Xenon parts are kept.
- Start a new game. In an existing save, equipment on changed slots may be
  dropped.

### 2026-11-20: split into six mods

- The merged Satellite Grid mod is now six mods. Each one has its own folder
  and content id.
- Satellite Grid keeps the grid order, its script, and the mk3 satellite and
  resource probe. Its id and folder name did not change.
- Loot and Salvage gets the Lockbox Collector and Abandoned Ship Explorer
  orders, the abandoned ship clean-up script, and a salvage delivery counter.
- Fleet Tools gets the Expert auto-trade order, the trade and mining fleet
  scripts, the assist order, and the cargo basket and storage changes.
- Player Shipyard gets the player-race ships, engines, shields, turrets and
  station build modules.
- DLC Patches gets the patches for DLC content and the Ventures wares.
- Cheats gets the Cheat Script order and the stat and achievement changes.
- Removed from Player Shipyard: the custom 3D models of the `ship_pla_*`
  ships. They made the ships unbalanced and will be replaced by a different
  approach.
- Removed: one unused text page, three stale language files that overrode
  current text, and some empty folders.
- Saves from the merged mod are not compatible. Remove the old
  `extensions\SatelliteGrid` folder before you install.

## Licence and credits

- The author's own work is licensed under the MIT licence. See `LICENSE`.
- X4: Foundations, its data formats and any fragments of game files in these
  patches belong to Egosoft GmbH. They are not covered by the MIT licence. See
  the scope section of `THIRD-PARTY-NOTICES.md`.
- The Expert trade routine is derived from Egosoft's advanced trade routine.
- Some scripts are built on the structure of scripts from JanPanthera's mods,
  Jan Görl (JanPanthera). They are MIT licensed. The files concerned and his
  licence text are in `THIRD-PARTY-NOTICES.md`.
- You need a legal copy of X4: Foundations and of each DLC that a mod depends
  on.
