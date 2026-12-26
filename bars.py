import sys
bpm = float(sys.argv[1]) if len(sys.argv) > 1 else 140.0
sec = float(sys.argv[2]) if len(sys.argv) > 2 else 12.0
bars = (sec / 60.0) * bpm / 4.0
print(f"{bpm:.0f} BPM over {sec:.0f}s = {bars:.2f} bars (4/4)")
