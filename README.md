# ZFLAG — official website and Windows installer

This repository contains the [ZFLAG desktop website](index.html), its Render static-site configuration, and its **published Windows installer**.

## Download the latest ZFLAG for Windows 10/11 (x64)

**v2.0.66 — published December 10, 2026:** The main desktop installer includes FFM 4.3.1 individual preset selection in the Flag Library. The release reports successful offline regression and Windows installation tests. FFM 4.3.3 is not integrated, and no upstream memory/offset code was imported.

**v2.0.65 — native compatibility diagnosis:** ZFLAG now records a verified missing-container failure for the current Roblox PID, clearly shows native injection as unavailable, and prevents repeated large native scans for that PID. A Windows named-mutex guard prevents new duplicate backend processes. Stage safe config remains available for officially supported startup flags. This does not alter Roblox memory discovery or prove new FastFlags work.

**v2.0.64 fixes the stuck-at-zero bulk UI:** a 35-second native batch timeout, responsive Stop that terminates only ZFLAG's helper process, honest elapsed scan status, recovery from lost backend polling, and more legible toolbar layout. Native writes and in-game effectiveness remain unverified outside Windows CI.

**v2.0.63 adds a confirmed-failure-only fallback draft:** after a native apply result, the installed editor can copy explicit failures into a separate preset for another manual attempt using the alternative existing engine. Unverified outcomes are excluded, and automatic dual-engine memory writes, a faster engine, and broader Roblox flag support are not claimed.

**[Download ZFLAG_Setup.exe — v2.0.66](https://github.com/MadeByZebra/zflag-site/releases/download/v2.0.66/ZFLAG_Setup.exe)**

- **FastFlag Library is IN the installed Windows app**, not just the browser: click **Flag Library** in the sidebar.
- **v2.0.62** also corrects a proven data import error: 81 archive notes and 9 invalid-format names had been mistakenly presented as flags. It keeps separate value/description fields, typed JSON validation, centered top navigation and smoother transitions.
- Contains **15,875 valid-format identifiers** from the merged historical JSONs, archived values, inferred descriptions, category filters, pagination (80 rows/page), editable values, and categorized premade configurations.
- Add a selected flag or premade configuration to the editor. Nothing is automatically injected by browsing.
- The installer is a standalone Windows EXE and keeps the existing native engine, configuration workflows, and update behavior.
- Automated offline tests, frontend/native builds, NSIS installation, and Windows smoke tests passed. In-game effectiveness of individual FastFlags was **not** verified.
- The executable is unsigned; Windows SmartScreen may warn. Check the checksum on the [v2.0.62 release page](https://github.com/MadeByZebra/zflag-site/releases/tag/v2.0.62).

**[Successful Windows build and integration tests](https://github.com/MadeByZebra/zflag-site/actions/runs/40782936802).**

## Native engine troubleshooting — December 17, 2026

If the Activity console reports `FastFlag container not found in memory`, successful memory writes have not been established. Process detection and valid JSON do not imply native engine compatibility. Do not repeatedly attempt the same failing batch.

Use the separate supported local configuration utility instead: [published supported-config v1.0.0](https://github.com/MadeByZebra/zflag-site/releases/tag/safe-config-v1.0.0). Close Roblox, import a JSON preset, preview the allowlisted settings, stage the file, and restart Roblox. The utility backs up existing settings. It is not a live injector.

Supported-config v1.0.1 source adds individual selection from preset collections and explicit integer 0/1 regression coverage. Its Windows release is pending successful CI. The main desktop executable and native injection engine are unchanged.

## True Black website refresh — October 27, 2026

The homepage and documentation are the two published HTML pages. Both use the original `zflag-logo.png` for page branding and favicon. The homepage's default dark theme is true black (`#000000`) with subtle dark cards, white/silver controls, and no blue-gray page gradients. Documentation uses the same visual system. Mobile documentation navigation closes on outside tap and guide search no longer rewrites the current URL. The redesigned interactive app preview and v2.0.58 installer download are preserved. **This is a website-only release, not an update to the Windows executable.**

Check `/build-status.txt` on the production hostname for the current `desktop-library-v259` and `/docs/` for its original Z logo.

## Website redesign and live deployment verification — October 27, 2026

The root homepage uses **Atelier Design 04**: a redesigned centered hero, large product preview, metallic-blue theme, and product feature cards. The interactive desktop preview, documentation and v2.0.58 installer link remain intact. The Windows injector engine has not been modified by this website redesign.

The Render configuration publishes the repository **root** from the **main** branch. Open `/build-status.txt` on the actual site hostname to verify the deployment. The website HTML also includes `zflag-site-build=2026-10-27-atelier-v4`. If these are missing from the live hostname, verify the Render service's connected repo, branch and deployment status. A GitHub push by itself does not prove a live Render update.

## Website and hosting

The website source is `index.html`. Its **Download** controls use the explicit verified GitHub release asset above. `render.yaml` configures Render hosting. Existing older .exe files in the repo are retained for rollback and are no longer referenced by current Download buttons.

For an existing connected Render service with auto-deploy enabled, pushing to `main` redeploys the site. Otherwise trigger a Render deployment of the latest `main` commit.

## Maintainer build

`.github/workflows/build-zflag-windows.yml` builds the Windows installer from the verified `zflag-desktop-source.b64` archive. The workflow builds the native C++ engine, Python sidecar, React frontend, Tauri NSIS installer, tests Windows installation and bundled backend startup, and publishes `ZFLAG_Setup.exe` with a checksum.

Source/build scripts are **maintainer-only** and are not part of the installer workflow exposed to downloaders.

ZFLAG v2.0.47 additionally passes a Windows regression test that installs again while its own GUI and backend are still running, then verifies the locked backend was replaced and restarted.

The v2.0.47 release uses the owner's blue metallic Z artwork across the desktop app, installer, shortcut and website icon. Desktop fixes include an opaque Windows WebView2 surface, less expensive CSS effects and safer polling/apply request behavior. Automated Windows installation passed; live Roblox memory injection and user-specific GPU flickering remain untested.

ZFLAG v2.0.47: owner's actual silver Z icon (without the previous artificial blue-glow treatment), unified matte/dark UI controls across Inject/Settings/Library/Agent, stronger native engine availability status, guard against backend restart during injections, accurate partial-result reporting, and activity chart improvements. 23/23 source tests, frontend/native builds, Windows NSIS install and running-backend reinstall tests passed. Live Roblox injection and end-user GPU/WebView2 flicker were not tested in CI.

ZFLAG v2.0.47: verified per-flag native result counts classify a mixed FastFlag batch as partial success, not a total 'Inject failed' error. The editor still displays which flags failed. Matched matte Inject/Editor/Agent/Library/Settings controls. Windows CI passed 29 source regressions, native and frontend builds, and installed-app/upgrade smoke tests. In-game effect and GPU-specific rendering issues are not verified by CI.

ZFLAG 2.0.47: The native engine writes flushed per-flag result checkpoints. After a timeout or lost final native report, the backend can recover validated native write acknowledgements, report the number that failed, and mark unprocessed flags unconfirmed. The browser's wait budget scales with batch size rather than ending at the old 90-second cutoff. Windows build: 34 tests passing, successful frontend/native compilation and install/upgrade smoke tests. Actual in-game effect and user-specific graphics issues remain unverified.

ZFLAG 2.0.47: Inject, Home injection shortcut, and Apply Supported controls now use a clear syringe icon instead of a generic Play triangle. 36 source tests passed, frontend/native engines built, installer and live-backend upgrade tests passed. Existing injection result logic preserved; live Roblox injection remains outside CI verification.

ZFLAG v2.0.47: Settings → General now has a one-click built-in updater that checks the latest stable official GitHub release, downloads and verifies its SHA-256, installs silently via a detached helper, then reopens ZFLAG. Existing local settings/flag data remain intact. The Editor toolbar flex-wraps rather than clipping the Inject control in narrow windows. Windows runner: 46 passing tests, frontend/native compilation, updater endpoint security check, fresh install, and reinstall while backend was running. A real cross-release update and GPU rendering at a user's display size have not been independently tested.









