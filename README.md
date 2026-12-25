![No Warp Tunnel](assets/banner.svg)

[![Latest release](https://img.shields.io/github/v/release/PeytonBlakeslee/NoWarpTunnel?label=release)](https://github.com/PeytonBlakeslee/NoWarpTunnel/releases/latest) ![Games: Borderlands 2 and The Pre-Sequel](https://img.shields.io/badge/games-BL2%20%7C%20TPS-orange) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Skips the warp tunnel when you fast travel or respawn in Borderlands 2 and Borderlands: The Pre-Sequel.

**[Download](https://github.com/PeytonBlakeslee/NoWarpTunnel/releases/latest)** · [Installation](#installation) · [User guide](mod/NoWarpTunnel/README.md) · [Report a problem](https://github.com/PeytonBlakeslee/NoWarpTunnel/issues)

## Features

- Puts you straight at your destination when you fast travel or respawn.
- Turn it on or off at any time, no restart needed.
- Does not change destinations or save files.

## Installation

You need the [Willow2 Mod Manager](https://bl-sdk.github.io/willow2-mod-db/) for your game.

1. Close the game.
2. If you have an older version, delete the `NoWarpTunnel` folder and `NoWarpTunnel.sdkmod` from `sdk_mods`, whichever you have. Your settings are stored separately and are kept.
3. Download **one** of these from the [Releases page](https://github.com/PeytonBlakeslee/NoWarpTunnel/releases). Both contain the same mod:
   - **`NoWarpTunnel.sdkmod`** (recommended): put the file in the game's `sdk_mods` folder. Do not unzip it.
   - **ZIP**, the folder version: extract it into `sdk_mods`, so that `sdk_mods/NoWarpTunnel/__init__.py` exists.
4. Start the game and open the Mods menu. Enable No Warp Tunnel if it isn't already.

Do not install both: the game would only load the folder. Versions before 2.6.0 only come as a ZIP. GitHub's own "Source code" downloads can't be installed.

## Help

There is nothing to configure. The [user guide](mod/NoWarpTunnel/README.md) explains how the mod works and what to do when something goes wrong.

## Compatibility

Borderlands 2 and Borderlands: The Pre-Sequel on Windows, in single player. In co-op the host controls travel, so the mod only does something when you host, and other players keep their tunnel. Co-op is untested. Proton and Wine are untested.

## More

[User guide](mod/NoWarpTunnel/README.md) · [Changelog](CHANGELOG.md) · [Report a problem](https://github.com/PeytonBlakeslee/NoWarpTunnel/issues) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)

This is an unofficial mod, not affiliated with Gearbox or 2K.

<details>
<summary>Other mods for Borderlands 2 and The Pre-Sequel</summary>

- [Auto Pickup](https://github.com/PeytonBlakeslee/AutoPickup)
- [Controller Deadzone Control](https://github.com/PeytonBlakeslee/ControllerDeadzone)
- [Controller Manager](https://github.com/PeytonBlakeslee/ControllerManager)
- [Loot Recovery](https://github.com/PeytonBlakeslee/LootRecovery)
- [OmniMovement](https://github.com/PeytonBlakeslee/OmniMovement)

</details>