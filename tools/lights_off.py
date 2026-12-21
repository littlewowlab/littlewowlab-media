#!/usr/bin/env python3
"""Lights-off ending for a lantern/glow clip (locked camera, no hands in frame).
Turns the daylight end of a clip into a dark room where only the lit parts glow.

usage: python3 tools/lights_off.py CLIP OUT.mp4 --src 17.7 --box x0,y0,x1,y1 --rim Y
         [--day 0.7] [--fade 0.35] [--dark 4.0] [--zoom 1.3]
--box = lantern bounding box in source pixels, --rim = y below which the outside wall starts.
Video only (add audio when joining). 1080x1920, 30 fps.
"""
import argparse, subprocess
import cv2, numpy as np
p = argparse.ArgumentParser()
p.add_argument("clip"); p.add_argument("out")
p.add_argument("--src", type=float, required=True); p.add_argument("--box", required=True)
p.add_argument("--rim", type=int, required=True)
p.add_argument("--day", type=float, default=0.7); p.add_argument("--fade", type=float, default=0.35)
p.add_argument("--dark", type=float, default=4.0); p.add_argument("--zoom", type=float, default=1.3)
a = p.parse_args()
cap = cv2.VideoCapture(a.clip); sfps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, int(a.src * sfps)); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
med = np.median(np.stack(fr[len(fr)//3:]), 0).astype(np.uint8)   # static, noise-free plate
lin = (med / 255.0) ** 2.2
H, W = lin.shape[:2]; x0, y0, x1, y1 = map(int, a.box.split(","))
warm = med[..., 2].astype(np.float32); grn = med[..., 1].astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]
box = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
mouth = box & (((xx-(x0+x1)/2)/((x1-x0)/2))**2 + ((yy-(y0+a.rim)/2)/((a.rim-y0)/2))**2 < 1)
stars = (box & ~mouth & (yy > a.rim - 12) & (np.maximum(warm, grn) > 132)).astype(np.float32)
n, lab, st, _ = cv2.connectedComponentsWithStats(stars.astype(np.uint8), 8)
for i in range(1, n):
    if st[i, 4] < 400: stars[lab == i] = 0
stars = cv2.GaussianBlur(stars, (0, 0), 1.2)[..., None]
mouthm = cv2.GaussianBlur(mouth.astype(np.float32), (0, 0), 2)[..., None]
sat = lin / (lin.max(2, keepdims=True) + 1e-4)
star_e = stars * (0.8 * sat ** 1.25 + 0.2 * lin) * 0.95
warmc = np.array([0.35, 0.66, 1.0])                                 # BGR candle light
depth = np.clip((yy - y0) / (a.rim - y0), 0, 1)[..., None]
mouth_e = mouthm * lin * warmc * (0.9 + 1.6 * depth)
E = star_e + mouth_e
g = lambda s: cv2.GaussianBlur(E, (0, 0), s)
spill = lin * (g(45) * 4 + g(110) * 6)                              # coloured light on the table
night = lin * np.array([0.07, 0.036, 0.026]) + spill + E + g(9) * 0.22 + g(30) * 0.16
tone = lambda v: (np.clip(1 - np.exp(-1.5 * v), 0, 1) ** (1/2.2) * 255)
nightf = tone(night)
OW, OH = 1080, 1920; cx, cy = (x0+x1)/2, (y0+y1)/2
ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r","30","-i","-",
  "-c:v","libx264","-crf","16","-pix_fmt","yuv420p",a.out], stdin=subprocess.PIPE)
N = round((a.day + a.dark) * 30); rng = np.random.default_rng(3)
for i in range(N):
    t = i / 30; k = np.clip((t - a.day) / a.fade, 0, 1); k = k*k*(3-2*k)
    d = fr[min(int(t * sfps), len(fr)-1)].astype(np.float32)
    fl = 1 + 0.025*np.sin(t*9.1) + 0.018*np.sin(t*14.7+1)
    im = d if k == 0 else d*(1-k) + nightf*k*(fl if k == 1 else 1)
    q = np.clip((t - a.day) / a.dark, 0, 1); q = q*q*(3-2*q); z = 1 + (a.zoom-1)*q
    s = OW / W * z; tx = OW/2 - cx*s; ty = OH*0.5 - cy*s
    tx = min(0, max(OW - W*s, tx)); ty = min(0, max(OH - H*s, ty))
    b = 0 if z == 1 else 1; M = np.float32([[s, 0, tx], [0, s, ty]])
    if q == 0: M = np.float32([[OW/W, 0, 0], [0, OH/H, 0]])
    o = cv2.warpAffine(im.astype(np.float32), M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o += rng.normal(0, 1.2, (OH, OW, 1))                            # light grain, avoids banding
    ff.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(a.out, N/30)
