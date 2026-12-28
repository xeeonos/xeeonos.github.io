# How the screenshots and videos were made
The real XeeonOS 27 desktop, not drawings: Arch packages of the snapshot 2026/12/27, plus core `testing`
(3aca706: Settings pages, Shell, Dock, Assistant) and extensions `testing` (Sharing), in a Docker container running
systemd and a headless GNOME session (2560x1600, scale 2).
Invented: user, computer "Aurora", nearby devices (`peers.py`), and what `xctl` answers (`xctl`: version 27.0-1S1).
1. container `arch` from archlinux: `pk.sh`, `b.sh` (builds core), xshare built with cargo, `setup.sh`; commit as `xeelab`
2. `startlab.sh`, `boot.sh`, `gdctl set -L -M Meta-0 --primary --scale 2`, `home.sh`, `s1.sh`
3. `run shoot-*.py`: Shell.Eval places windows; the gestures emit the signals of GNOME's own swipe trackers
   (the ones a touchpad drives), one screenshot per step
4. `crop.sh <site>/img` and `video.py` make img/ and video/. The timing table in video.py must match site.js.
To shoot the final 27.0 again: use the stable's sources and repeat.
