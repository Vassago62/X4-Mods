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
The prices and production recipes of the Player Shipyard engines and shields are derived from Egosoft's Terran equipment values. The nanite production methods in Player Shipyard re-state Egosoft's production recipes for the products concerned with shorter cycle times, and the prices and recipes of the nanite production modules are derived from Egosoft's production module values.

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
- everything under `VS_PlayerShipyard/assets/`
- every other file under an `assets/` folder that is not an XML diff patch
  (models, textures, full component and macro files), except the two
  satellite macros in `VS_SatelliteGrid`
- the `.xsd` schema files, which are Egosoft's

The project files (`.vcxproj`) still list most of these files by name.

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