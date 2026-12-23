# PSP for Android

Built on [PPSSPP](https://github.com/hrydgard/ppsspp) 2.0.2. Current stage: an unchanged PPSSPP build, to prove the pipeline works.

## Get the APK
Actions tab → **Build APK** → open the latest successful run → download **PSP-apk** and unzip it.

This build uses PPSSPP's own package name, so uninstall the official PPSSPP first if Android refuses to install it.

## Firmware
No Sony firmware or games are included. In the app: Settings → System → PSP firmware (XMB), then supply the official 6.61 update.

## Licence
GPL-2.0-or-later, as PPSSPP requires. PPSSPP is © its authors. Source for this build: the commit pinned in `.github/workflows/build-apk.yml`, plus the changes made in that file.

Not affiliated with Sony or the PPSSPP project.
