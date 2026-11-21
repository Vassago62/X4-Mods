# VS mods for X4: Foundations

These are six small mods for X4: Foundations, made by Vassago62. They add
satellite grids, lockbox and wreck salvage, fleet tools, player-built ships,
patches for some DLC content, and a cheat order for testing.

Each mod is in its own folder. You can enable them all, or only the ones you
want. Two mods need others, as listed below.

## Status

- Checked against the X4 Foundations 9.00 game files.
- Not yet tested in the game. Nothing here has been played yet.
- The repository holds code only. Some mods are incomplete without local
  game assets. See "What is not in this repository".

## The six mods

Each mod has a source folder in this repository and an installed folder in the
game. The content id is the id the game uses. Dependencies are copied from each
mod's `content.xml`.

| Mod | Source folder | Installed folder | Content id | What it does | Required | Optional |
|---|---|---|---|---|---|---|
| Satellite Grid (version 3) | `VS_SatelliteGrid` | `SatelliteGrid` | `vs_1000000` | Adds a grid order. The ship deploys satellites around the centre of a sector, out to a set radius. Adds the Super Advanced Satellite (mk3) and the Advanced Resource Probe. | none | none |
| Loot and Salvage | `VS_LootAndSalvage` | `LootAndSalvage` | `vs_1000001` | Adds the Lockbox Collector and Abandoned Ship Explorer orders. Adds a clean-up script for abandoned ships and changes some lockbox drops. | none | none |
| Fleet Tools | `VS_FleetTools` | `FleetTools` | `vs_1000002` | Adds an Expert auto-trade order and an assist order. Adds scripts for trade and mining fleets. Adds more wares to the universal cargo basket, and lets listed container storage carry liquid and solid wares. | none | none |
| Player Shipyard | `VS_PlayerShipyard` | `PlayerShipyard` | `vs_1000003` | Adds 11 player-race ships (S, M and L). They use the Terran DLC ship models. Also adds engines, shields, turrets, weapons and M and L station build modules. Grants its blueprints on a new game. | `ego_dlc_terran`, `ego_dlc_split`, `ego_dlc_pirate` | `vs_1000000` |
| DLC Patches | `VS_DLCPatches` | `DLCPatches` | `vs_1000004` | Patches content from the Split, Pirate and Boron DLCs, and some Ventures wares. Adds production methods and icons, and grants some blueprints. | `ego_dlc_split`, `ego_dlc_terran`, `ego_dlc_pirate`, `ego_dlc_boron` | `ego_dlc_ventures`, `vs_1000000` |
| Cheats | `VS_Cheats` | `Cheats` | `vs_1000005` | Adds the Cheat Script order. It can run a satellite grid, add blueprints and adjust some achievement stats. Changes some equipment mod values. | `vs_1000000` | `vs_1000003` |

Two notes on dependencies:

- Player Shipyard and DLC Patches add production methods to the satellite
  wares. If Satellite Grid is off, the game logs a "no match" line for those
  two changes. This is harmless.
- Cheats can add Terran content even when Terran is not installed. That option
  is off by default.

## Install and build

Build the mods from the source files. The projects copy the files into your
game folder.

1. Install Visual Studio with the C++ build tools, the `v145` platform toolset
   and a Windows 10 or Windows 11 SDK. The solution was saved by Visual Studio
   version 18.
2. Set a user environment variable named `X4_GAME_DIR`. Its value is the path
   to your game folder, `<your X4 Foundations folder>`. This is the folder that
   contains the `extensions` folder. Restart Visual Studio after you set it.
3. Move any old `extensions\SatelliteGrid` folder and any old
   `extensions\PlayerShipyard` folder out of the `extensions` folder. Move
   them, do not rename them in place. The game loads every folder inside
   `extensions`. The build does not remove old files, so do this before
   step 6.
4. Open `VS_X4Mods.sln` in the repository folder.
5. Set the configuration to `Release` and the platform to `x64`. The `Win32`
   configurations do not copy any files.
6. Choose Build, then Build Solution.
7. Each project copies its files to `%X4_GAME_DIR%\extensions\<installed folder>`.
   The installed folder names are in the table above.
8. The build copies files into the game folder. It does not remove files that
   are already there.
9. Start the game. Open the Extensions menu and check that the six mods are
   listed and enabled. Start a new game. Saves from the old merged mod do not
   work with these mods.

## What is not in this repository

This repository holds code only. The following files exist in the author's
working copy and are left out on purpose. Without them, the mods are
incomplete.

- `VS_PlayerShipyard/t/0001.xml`, the English text page. It contains Egosoft
  text. Player Shipyard has no English text in this repository.
- `VS_PlayerShipyard/assets/`: the textures and the macro files. No component
  files remain there. The ships reference Egosoft's Terran DLC ship definitions
  and models by name. No Egosoft model or ship definition file is in this
  repository or in the mod.
- `VS_LootAndSalvage/md/notifications.xml`. It re-states a block of an Egosoft
  script and is held back until it is rewritten.
- `VS_DLCPatches/extensions/ego_dlc_pirate/md/story_thefan.xml`. It patches a
  story script from a paid DLC.
- Other files under any `assets/` folder: models, textures and full game
  files. The XML diff patches under `assets/` are included, plus two satellite
  macros.
- The `.xsd` schema files, which belong to Egosoft.

Some files from the old merged mod were never listed in its project and are not
installed by these mods. Their fate is not decided.

A clone of this repository has not been built. The projects list some files
that are not in the clone, so a build from a clone may report missing files.

## Known limitations

- Not tested in the game. Behaviour, load order and optional dependencies are
  not yet confirmed.
- The satellite grid order has a known bug at `aiscripts/SatelliteGrid.xml`,
  line 82. It is not fixed in this release.
- Some selectors do not match in 9.00. The game logs errors for
  `order.assist.xml`, two selectors in `libraries/drops.xml`, and two in
  `libraries/equipmentmods.xml`.
- Some item names show a text reference, `{414157,901}`, because that text
  does not exist.
- Several patches are whole-block copies from 2022. Some do not match 9.00 and
  may need rewriting.
- Several scripts write debug files into the game's debug folder, for example
  a `satellite_grid` folder. This logging is always on and is not yet switched
  off.
- The Cheats mod can add a Terran ware without requiring the Terran DLC. The
  option is off by default.
- In game version 9.00, the mod's own S and M engines and shields cannot be
  fitted to its S and M ships. The 9.00 S and M slots need `advanced`
  equipment, and the mod's engines and shields are still `standard`. Vanilla
  S and M engines and shields fit. The L ships are not affected. This comes
  from the game files and is not yet confirmed in game. A fix is planned.
- The ships keep the mod's own hull, mass and storage values, but now use the
  Terran ships' engine mounts. The L ships have one engine instead of three.
  The three S ships have fewer engines than before. Expect lower speed.
- The L destroyer's three main-gun slots take Terran destroyer main batteries
  only. The mod does not grant that blueprint.
- The ship macros do not set the newer 9.00 flight properties, so handling is
  untested.
- Player Shipyard needs its unpublished assets and English text to work fully.
  DLC Patches lacks one patch file, the Pirate story patch. See "What is not in
  this repository".

## Changelog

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
