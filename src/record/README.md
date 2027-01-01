# How the screenshots and videos were made
The real XeeonOS 27 desktop, not drawings: Arch packages of the snapshot 2026/12/27, plus the stable XeeonOS 27.0-1S50: core `v27.0-1S50`
(5e140ca: Settings pages, Shell, Dock, Assistant) and extensions `stable` (a16d9ae, Sharing), in a Docker container running
systemd and a headless GNOME session (2560x1600, scale 2).
Invented: user, computer "Aurora", nearby devices (`peers.py`), and what `xctl` answers (`xctl`: version 27.0-1S50).
1. container `arch` from archlinux: `pk.sh`, `b.sh` (builds core), xshare built with cargo, `setup.sh`; commit as `xeelab`
2. `startlab.sh`, `boot.sh`, `gdctl set -L -M Meta-0 --primary --scale 2`, `home.sh`, `s1.sh`
3. `run shoot-*.py`: Shell.Eval places windows; the gestures emit the signals of GNOME's own swipe trackers
   (the ones a touchpad drives), one screenshot per step
4. `crop.sh <site>/img` and `video.py` make img/ and video/. The timing table in video.py must match site.js.
To shoot a later version: use its sources and repeat.

Before the shots: in Pictures the XeeonOS wallpapers have readable names ("Glass chip.jpg", no -l/-d) and the desktop
has the folders Trips and House, Fold.jpg and Weekend.md.
By hand: `img/desktop-{l,d}.webp` = the whole desk shot at 2000x1250; `img/desktop-icons.webp` = the top left
1600x1000 of the icons shot at 1280x800; `img/og.jpg` = desktop-l at 1200x750, cut to 1200x630 from the top.
