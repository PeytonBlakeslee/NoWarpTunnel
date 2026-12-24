# No Warp Tunnel 2.6.0

Skips the warp tunnel when you fast travel or respawn in Borderlands 2 and Borderlands: The Pre-Sequel.

## Install

You need the [Willow2 Mod Manager](https://bl-sdk.github.io/willow2-mod-db/) for your game.

1. Close the game.
2. Delete the `sdk_mods/NoWarpTunnel` folder if you have an older version. Your settings are stored separately and are kept.
3. Download the ZIP from the [Releases page](https://github.com/PeytonBlakeslee/NoWarpTunnel/releases) and extract it into the game's `sdk_mods` folder, so that `sdk_mods/NoWarpTunnel/__init__.py` exists.
4. Start the game and open the Mods menu. Enable No Warp Tunnel if it isn't already.

GitHub's own "Source code" downloads can't be installed.

To uninstall, close the game and delete the `sdk_mods/NoWarpTunnel` folder.

There is nothing to configure. Turn the mod on or off at any time, no restart needed. It does not change destinations or save files.

## How it works

The tunnel is a real place in the game's always-loaded `Loader` map. When the game moves a player, it asks for a spot in the tunnel to hold them in. While the mod is enabled it answers that there is none, and the game puts you straight at your destination.

The tunnel also gives the game time to load the destination, so you may briefly see scenery pop in after arriving. Loading screens are not affected.

## If something goes wrong

- **The mod isn't in the menu:** make sure `sdk_mods/NoWarpTunnel/__init__.py` exists, and that there is only one copy of the mod.
- **The tunnel still appears:** in co-op the mod only works for the host. Otherwise, note the map and the destination.
- **Anything else:** [Report it](https://github.com/PeytonBlakeslee/NoWarpTunnel/issues) with the game, what you did, whether you were alone or in co-op, and the matching lines from `Binaries/Win32/Plugins/unrealsdk.log`. Remove personal names and paths first.

## Compatibility

Borderlands 2 and Borderlands: The Pre-Sequel on Windows, in single player. In co-op the host controls travel, so the mod only does something when you host, and other players keep their tunnel. Co-op is untested. Proton and Wine are untested.
