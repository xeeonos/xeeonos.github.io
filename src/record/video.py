"""Turns the captured steps into the site's videos (see README.md).
Usage: video.py <captures folder> <output folder>"""
import json, subprocess, sys
S, O = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
# The gesture: (second, progress); the same table is in site.js.
K = [(0, 0), (.9, 0), (1.9, .42), (2.4, .42), (2.9, .25), (4.0, 1), (5.2, 1), (6.4, 0), (7.2, 0)]


def progress(t):
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b:
            u = (t - a) / (b - a)
            return x + (y - x) * u * u * (3 - 2 * u)
    return 0


def encode(name, frames, fps):
    with open(f'/tmp/{name}.txt', 'w') as f:
        for x in frames:
            f.write(f"file '{S}{x}.png'\nduration {1 / fps}\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{S}{frames[0]}.png', '-vf', 'scale=1600:1000:flags=lanczos',
                    '-c:v', 'libwebp', '-quality', '82', f'{O}{name}.webp'], check=True)
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'/tmp/{name}.txt',
        '-r', str(fps), '-vf', 'scale=1600:1000:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-threads', '2',
        '-preset', 'medium', '-crf', '23', '-movflags', '+faststart', '-an', f'{O}{name}.mp4'])


jobs = [encode(n, [f'{k}{round(progress(i / 30) * 96):03d}' for i in range(216)], 30)
        for n, k in (('overview', 'ov'), ('workspace', 'ws'))]
# The window that grows and shrinks: captured slowed down, played at its real speed.
log = json.load(open(S + 'mx.json'))
frames = ['mx_start'] * 100
for ph, hold in (('a', 150), ('b', 80)):
    steps = [(t, i) for p, i, t in log if p == ph]
    for f in range(int(.42 * 60)):
        frames.append(f'mx{ph}{min(steps, key=lambda s: abs(s[0] - f / 60))[1]:02d}')
    frames += [frames[-1]] * hold
jobs.append(encode('grow', frames, 60))
for j in jobs:
    j.wait()
