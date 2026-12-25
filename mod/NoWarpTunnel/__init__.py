"""Skip the warp tunnel shown while travelling and respawning.

The tunnel is a real place: a `HoldingAreaDestination` in the always-loaded `Loader` map. When the
game moves a player it asks that actor for a spot to hold them in, by calling `GetNextExitPoint`. If
there isn't one, it uses its own built-in fallback, and places the player straight at their
destination. This mod simply gives that "no spot" answer.
"""

import json
import tempfile
from pathlib import Path
from typing import Any

from mods_base import SETTINGS_DIR, build_mod, hook
from unrealsdk import logging
from unrealsdk.hooks import Block, Type
from unrealsdk.unreal import BoundFunction, UObject, WrappedStruct

SETTINGS_FILE = SETTINGS_DIR / "NoWarpTunnel.json"
LEGACY_SETTINGS_FILE = SETTINGS_DIR / "4NoWarpTunnel.json"


# Shared by every teleporter destination, but only runs when someone is actually being moved
@hook("Engine.TeleporterDestination:GetNextExitPoint", Type.PRE)
def skip_holding_area(
    obj: UObject,
    args: WrappedStruct,
    _ret: Any,
    _func: BoundFunction,
) -> tuple[type[Block], None] | None:
    if obj.Class.Name != "HoldingAreaDestination":
        return None

    # The host runs this for everyone. The holding area also waits for maps to stream in, and we
    # can't tell how far along a remote player is, so leave them with the normal behaviour.
    controller = getattr(args.TeleportActor, "Controller", None)
    if controller is None or not controller.IsLocalPlayerController():
        return None

    # The explicit None matters, a bare Block would leave the caller's variable unmodified
    return Block, None


def migrate_legacy_settings() -> None:
    """Carries over settings from when the mod folder was called `4NoWarpTunnel`."""
    if SETTINGS_FILE.exists() or not LEGACY_SETTINGS_FILE.is_file():
        return
    try:
        raw = LEGACY_SETTINGS_FILE.read_bytes()
        if not isinstance(json.loads(raw), dict):
            raise ValueError("not a settings file")
        # Renaming publishes only a complete file and, on Windows, never replaces an existing one
        with tempfile.TemporaryDirectory(dir=SETTINGS_DIR) as folder:
            staged = Path(folder) / SETTINGS_FILE.name
            staged.write_bytes(raw)
            staged.rename(SETTINGS_FILE)
    except (FileNotFoundError, FileExistsError):
        pass
    except (OSError, ValueError) as ex:
        logging.warning(f"No Warp Tunnel: couldn't import old settings: {ex}")


migrate_legacy_settings()
mod = build_mod(settings_file=SETTINGS_FILE)
