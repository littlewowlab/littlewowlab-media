#!/usr/bin/env python3
"""Bake a licensed music track into a video, synced so a strong beat / section
change lands exactly on the reveal and beats land on the cuts.

usage: python3 tools/music.py VIDEO TRACK OUT --reveal 7.92 [--cuts 5.0,7.92]
                              [--orig-db -12] [--offset SECONDS]

- Only use tracks listed in music/LIBRARY.md (licensed for any video, no
  attribution). The mp3 files themselves are NOT kept in this public repo.
- Picks the track offset automatically (prints the top candidates); --offset
  forces one. Original clip audio (paper sounds) stays underneath at --orig-db.
- Output is loudness-normalised to -14 LUFS (social standard), AAC 192k.
"""
import argparse, subprocess, json, sys
import numpy as np
import librosa


def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path])
    return float(out)


def analyse(track):
    y, sr = librosa.load(track, sr=22050, mono=True)
    hop = 512
    onset = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    tempo, beats = librosa.beat.beat_track(onset_envelope=onset, sr=sr, hop_length=hop)
    bt = librosa.frames_to_time(beats, sr=sr, hop_length=hop)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rt = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
    return dict(y=y, sr=sr, beats=bt, rms=rms, rt=rt, onset=onset,
                tempo=float(np.atleast_1d(tempo)[0]), length=len(y) / sr)


def mean_rms(a, t0, t1):
    m = (a["rt"] >= t0) & (a["rt"] < t1)
    return float(a["rms"][m].mean()) if m.any() else 0.0


def onset_at(a, t):
    i = int(round(t * a["sr"] / 512))
    lo, hi = max(0, i - 2), min(len(a["onset"]), i + 3)
    return float(a["onset"][lo:hi].max()) if hi > lo else 0.0


def choose(a, vlen, reveal, cuts):
    beats = a["beats"]
    peak = float(np.percentile(a["rms"], 95)) or 1.0
    onmax = float(np.percentile(a["onset"], 99)) or 1.0
    cands = []
    for b in beats:
        off = b - reveal
        if off < 0 or off + vlen > a["length"] - 0.5:
            continue
        jump = (mean_rms(a, b, b + 1.5) - mean_rms(a, b - 1.5, b)) / peak  # section change at reveal
        jump = 1.5 * jump if jump > 0 else jump
        hit = onset_at(a, b) / onmax                                        # punchy hit at reveal
        start_level = mean_rms(a, off, off + 1.5) / peak                   # no quiet intro
        body = mean_rms(a, off, off + vlen) / peak
        cut_ok = 0.0
        for c in cuts:
            d = np.min(np.abs(beats - (off + c)))
            cut_ok += 1.0 if d < 0.06 else (0.5 if d < 0.12 else 0.0)
        score = 3.0 * jump + 0.6 * hit + 0.4 * min(start_level, 1) + 0.3 * body + 0.4 * cut_ok
        if start_level < 0.25:
            score -= 1.0
        gap = min(mean_rms(a, t, t + 1.0) for t in np.arange(off, off + vlen - 1.0, 0.25)) / peak
        if gap < 0.12:                                                      # dead air inside the video
            score -= 1.5 * (0.12 - gap) / 0.12 + 0.5
        cands.append((score, off, dict(jump=round(jump, 2), hit=round(hit, 2),
                                       start=round(start_level, 2), cuts=cut_ok)))
    cands.sort(key=lambda x: -x[0])
    return cands


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video"); p.add_argument("track"); p.add_argument("out")
    p.add_argument("--reveal", type=float, required=True)
    p.add_argument("--cuts", default="")
    p.add_argument("--orig-db", type=float, default=-12.0)
    p.add_argument("--offset", type=float)
    p.add_argument("--fade-out", type=float, default=0.8)
    args = p.parse_args()

    vlen = dur(args.video)
    cuts = [float(c) for c in args.cuts.split(",") if c.strip()]
    a = analyse(args.track)
    print(f"track tempo ~{a['tempo']:.0f} bpm, {a['length']:.0f}s; video {vlen:.2f}s, reveal {args.reveal}s")
    if args.offset is None:
        cands = choose(a, vlen, args.reveal, cuts)
        if not cands:
            sys.exit("no usable offset in this track")
        for s, o, info in cands[:5]:
            print(f"  offset {o:7.2f}s  score {s:5.2f}  {info}")
        off = cands[0][1]
    else:
        off = args.offset
    print(f"using offset {off:.2f}s (music beat at {off + args.reveal:.2f}s lands on reveal)")

    has_audio = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                                "stream=index", "-of", "csv=p=0", args.video],
                               capture_output=True, text=True).stdout.strip() != ""
    fo = max(0.0, vlen - args.fade_out)
    music = (f"[1:a]atrim={off:.3f}:{off + vlen:.3f},asetpts=PTS-STARTPTS,"
             f"afade=t=in:st=0:d=0.08,afade=t=out:st={fo:.2f}:d={args.fade_out}[m]")
    if has_audio:
        fc = (music + f";[0:a]volume={args.orig_db}dB[o];[m][o]amix=inputs=2:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        fc = music + ";[m]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", args.video, "-i", args.track, "-filter_complex", fc,
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
           "-t", f"{vlen:.3f}", "-movflags", "+faststart", args.out]
    subprocess.check_call(cmd)
    print(json.dumps({"out": args.out, "offset": round(off, 3), "track": args.track}))


if __name__ == "__main__":
    main()
