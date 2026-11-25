# Third-party notices

## Scope of the MIT licence

The MIT licence in `LICENSE` covers the author's original work only.

X4: Foundations, its data formats, and any fragments of game files reproduced
in these patches remain (c) Egosoft GmbH and are not licensed under MIT. This
applies, for example, to whole-block `<replace>` operations that re-state part
of a game file, and to the Expert trade routine
(`VS_FleetTools/aiscripts/order.trade.routine.expert.xml`), which is derived
from Egosoft's `order.trade.routine.advanced.xml`.
The same applies to the two satellite macros in `VS_SatelliteGrid`, which are
derived from Egosoft's satellite and resource probe macros, and to ware, ship
and other library entries modelled on Egosoft's definitions.
The prices and production recipes of the Player Shipyard engines and shields are derived from Egosoft's Terran equipment values. The Mk1 to Mk3 shield values and prices are derived from Egosoft's Xenon shield values. The Mk4 to Mk6 shield capacities and delays are derived from Egosoft's Terran shield values of the matching mark, and their recharge rates, and the factor applied to their Terran prices and recipes, use the ratio of an Egosoft Xenon shield recharge rate to an Egosoft Terran one. The hull, prices, production recipes, cargo and modifier values of the 11 hand-made Player Shipyard ships are derived from Egosoft's Terran ship values.

The nanite production methods in Player Shipyard (`nanite2`, `nanite4`, `nanite8` and their race variants) re-state Egosoft's production recipes for the products of all 60 production modules of the base game and the Split, Terran and Boron DLCs, with the same inputs, amounts and workforce effects and with the cycle time divided by 2, 4 or 8. The raw production methods (`raw` and its race variants) and the "Player" build recipes of the production modules are computed from Egosoft's recipes by replacing every intermediate ware with the raw resources needed to make it and adding 15%. The prices and build recipes of the nanite and raw production modules are Egosoft's production module values multiplied by 2.2, 4.4 or 8.8, and these module wares keep the transport class, volume, tags, research time and licence of the Egosoft module they copy. These values, in the marked `GENERATED:009` regions of `VS_PlayerShipyard/libraries/wares.xml`, are derived from Egosoft's game data and are not covered by the MIT licence.

The Mk2 ships in Player Shipyard are copies of 29 of Egosoft's combat ships (16 L, 12 XL and 1 M) from the base game and the Split, Terran, Pirate, Boron and Timelines DLCs. Two of them copy ships of the Timelines DLC, the Sapporo (`ship_ter_l_flagship_01_a`) and the Odachi (`ship_ter_m_corvette_02_a`). Each Mk2 ship ware keeps the description reference, transport class, volume, licence, build time and build wares of the Egosoft ship it copies, with the price multiplied by 1.5 and the build amounts multiplied by 1.15. Its "Player" build recipe is computed from that scaled recipe by replacing every intermediate ware with the raw resources needed to make it, and adding 15%. The Mk2 ship recipes have no research. The XL ship build module ware re-states, unchanged, the name and description references, build time, research and standard build recipe of Egosoft's XL ship build module and the price and Terran build recipe of the Terran DLC's XL ship build module, and adds a "Player" recipe computed the same way. These values, in the marked `GENERATED:010` regions of `VS_PlayerShipyard/libraries/wares.xml`, are derived from Egosoft's game data and are not covered by the MIT licence. The Mk2 ware ids and the lists in `VS_PlayerShipyard/md/playershipyard_mk2.xml` contain the ids of the Egosoft ships they copy.

DLC Patches names 8 ships and 31 equipment wares of the Timelines DLC by their Egosoft ware ids, in `VS_DLCPatches/libraries/wares.xml` and `VS_DLCPatches/md/setup_dlcpatches.xml`, and replaces their tags and owner faction. It contains no Timelines game file, text, model or texture. `libraries/icons.xml` refers to two Timelines ship icons by path and does not include them.

DLC Patches names component, connection, ware and group ids and tag strings from the base game, the Split, Terran, Pirate, Boron, Timelines and Envoy Pack DLCs, and from the Ventures extension, in its patch files, and contains no game file. The Player Shipyard medium laser turret uses Egosoft's Argon medium laser turret model by reference, and includes no model file.

DLC Patches names 4 ships and 5 equipment wares of Egosoft's Ventures extension by their Egosoft ware ids, in `VS_DLCPatches/libraries/wares.xml` and `VS_DLCPatches/md/setup_dlcpatches.xml`, and replaces their tags and owner faction. The prices and standard production recipes it gives the five equipment wares re-state, unchanged, those of five Egosoft base-game wares: `shield_arg_s_standard_01_mk1`, `shield_arg_s_standard_01_mk2`, `shield_arg_s_standard_01_mk3`, `weapon_gen_s_laser_01_mk1` and `engine_arg_s_allround_01_mk1`. The nine "Player" recipes for these wares in `VS_PlayerShipyard/libraries/wares.xml` are computed from Egosoft's standard recipe for the Ventures ship and from those five recipes, by replacing every intermediate ware with the raw resources needed to make it and adding 15%; the comments beside them re-state the source recipes. These values are Egosoft's game data and are not covered by the MIT licence. The repository contains no Ventures game file, script, text, model or texture.

The Cheats mod's `libraries/equipmentmods.xml` re-states Egosoft's equipment-mod entries (ware ids, selectors, property names and bonus structure). Each range is fixed at one of Egosoft's own 9.00 end values, chosen by the mod author. The ids, structure and values are Egosoft's and are not covered by the MIT licence.

The generated regions, and the matching lists in `VS_PlayerShipyard/index/macros.xml`, `libraries/icons.xml`, `md/playershipyard_nanite.xml`, `md/playershipyard_mk2.xml` and the project files, are written by `VS_PlayerShipyard/tools/gen_production_modules.py` (the `GENERATED:009` regions) and `VS_PlayerShipyard/tools/gen_mk2_ships.py` (the `GENERATED:010` regions), which share `VS_PlayerShipyard/tools/genlib.py`, from an unpacked copy of the game supplied by the person running them. The three scripts are the mod author's own work under the MIT licence and contain no game data. `libraries/icons.xml` refers to Egosoft's module and ship icons by their path in the game and its DLCs and does not include them.

`VS_LootAndSalvage/aiscripts/LockBoxCollector.xml` (the step that spawns a new lockbox) and `VS_LootAndSalvage/aiscripts/AbandonedShipExplorer.xml` (the step that sends a marine in a boarding pod to claim a ship) follow the sequence of script actions in Egosoft's X4: Foundations game files `md/placedobjects.xml` and `aiscripts/lib.respond.foundabandonedship.xml`, and reuse the short expressions and parameter values needed to call the same game functions, including the lockbox skill-factor formula. The marine restock step of `VS_LootAndSalvage/aiscripts/AbandonedShipExplorer.xml` calls the game's build and crew-hiring functions in the same way as Egosoft's `aiscripts/order.build.equip.xml`, `aiscripts/order.transferworkers.xml` and `aiscripts/interrupt.restock.xml`, and re-states the crew price formula from Egosoft's ship configuration menu (`ui/addons/ego_detailmonitor/menu_ship_configuration.lua`). The comments and log text in these two files are the mod author's own. Egosoft's game files are not included in this repository, and the MIT licence of this repository does not cover them.

The mods need a legitimate copy of the game, and of each DLC a mod depends on.

## Files not published

This repository holds code only. The following files exist in the author's
working copy and are deliberately left out, so the mods as published here are
incomplete without them:

- `VS_PlayerShipyard/t/0001.xml` (the English text page; it contains Egosoft
  text)
- `VS_DLCPatches/extensions/ego_dlc_pirate/md/story_thefan.xml` (patches a
  story script from a paid DLC)
- everything under `VS_PlayerShipyard/assets/`, including the nanite and raw production module macros, which are copies of Egosoft's macros with the name, texts and production method changed, and the 29 Mk2 ship macros and the XL ship build module macro, which are copies of Egosoft's macros with the name and, for the ships, the hull and physics values changed (for the build module, the maker race and one module set); `tools/gen_production_modules.py` and `tools/gen_mk2_ships.py` recreate them from a legitimate copy of the game
- every other file under an `assets/` folder that is not an XML diff patch
  (models, textures, full component and macro files), except the two
  satellite macros in `VS_SatelliteGrid`
- the `.xsd` schema files, which are Egosoft's

The project files (`.vcxproj`) and `VS_PlayerShipyard/index/macros.xml` still list most of these files by name.

## X4Mods_JP and JP_X4Mods_2023 by JanPanthera

Some scripts in this repository were built on the structure of scripts from
JanPanthera's X4 mods (https://github.com/JanPanthera/X4Mods_JP), which are
released under the MIT License. The scripts concerned are:

- `VS_LootAndSalvage/aiscripts/AbandonedShipExplorer.xml` (order scaffolding,
  order-tag renaming and cleanup, from `JP_AbandonedShipExplorer`)
- `VS_FleetTools/md/CreateMiningFleet.xml` (from `JP_CreateMiningFleet`)
- `VS_FleetTools/md/CreateTradeFleet.xml` (from `JP_CreateTradeFleet`)
- `VS_LootAndSalvage/md/AbandonedShipCleanup.xml`,
  `VS_LootAndSalvage/aiscripts/LockBoxCollector.xml` and
  `VS_SatelliteGrid/aiscripts/SatelliteGrid.xml` (shared structure)

`VS_SatelliteGrid/aiscripts/order.resupply.xml` and the marine restock step of `VS_LootAndSalvage/aiscripts/AbandonedShipExplorer.xml` build the ship's complete ammunition table (missiles, countermeasures and deployables) with code derived from `JP_ScriptLibrary/aiscripts/jp.lib.RestockDeployables.xml` and, for `AbandonedShipExplorer.xml`, `JP_ScriptLibrary/aiscripts/jp.lib.RestockEquipment.xml` in JanPanthera's newer repository JP_X4Mods_2023 (https://github.com/JanPanthera/JP_X4Mods_2023), also released under the MIT License, Copyright (c) 2022 Jan Görl / JanPanthera.

The original licence follows.

```
MIT License

Copyright (c) 2022 Jan Görl *JanPanthera*

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```