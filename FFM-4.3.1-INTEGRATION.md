# FFM 4.3.1 compatibility staging

Upstream: https://github.com/4anti/Roblox-Fastflag-Manager/releases/tag/v4.3.1
Signed tag resolves to commit `73bccbbffa6851a1da2368064ef33b11213bdcf2`. Supplied ZIP SHA-256: `2fedbe808e231e11dd9e72806c1db3062203ff4f329d16b27b364e5041e4aa5b`.

This branch adds clean-room compatibility for FFM preset collections to the existing allowlist-only configuration utility. It reads local JSON, lets users choose one preset, checks duplicate keys and file size, and keeps the existing typed allowlist, explicit staging and verified backup behavior. It does not execute upstream source or copy the upstream runtime, alter the existing installer, or change marketplace entitlements or production downloads.

Full replacement is not a verified drop-in upgrade. Upstream `src/core/preset_manager.py` contains `_r2_smear`, which may modify a preset value during save when the upstream integrity state is dirty. No such behavior is included here. The supplied source uses PolyForm Noncommercial 1.0.0; the project owner reports having permission, but no separate written grant was inspected. No upstream source is redistributed by this change.

Windows CI must pass before release. Branch builds cannot publish the standalone installer; only main may publish v1.0.1. The paid ZFLAG installer remains unchanged. XFLAG repository/source was not located, so no XFLAG build is represented by this branch.
