"""Best AI Shorts formula entry: writes one text to /output/entry.txt.

The formula has three locks, applied beat by beat to the example Short:
  hook      - exact first two seconds: opening frame, spoken line, open loop
  caption   - word-by-word style, font, colour highlights, placement
  retention - second-by-second beat map with a re-hook and a payoff/loop-back

Gate: the text must be 1-280 characters and not only whitespace.
Output must be byte-identical on every run (no timestamps, no randomness).
"""
import os, hashlib

TEXT = ("0-2s: alarm close-up, VO 'My wallet moved overnight.' Loop: what did it do? "
        "CAP: word-by-word Anton Bold, white, yellow $/nums, bottom. "
        "2-7 alarm+balance; 7-18 agent 02:00/03:30/05:00; 18-24 the failure; "
        "24-30 balance now+'Tomorrow: did it sell?' TOOLS: CapCut+TTS, 9:16.")

assert 1 <= len(TEXT) <= 280 and TEXT.strip(), "entry must be 1-280 chars"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(TEXT)
with open('/output/entry.txt', 'rb') as f:
    data = f.read()
print(len(data.decode('utf-8')), hashlib.sha256(data).hexdigest())
