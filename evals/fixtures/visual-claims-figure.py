"""Render a deliberately flawed synthetic figure for an editorial pilot.

Development-only fixture; matplotlib is not a Sopa runtime dependency.
Usage: uv run --with matplotlib python visual-claims-figure.py OUTPUT.png
"""

import json
from pathlib import Path
import statistics
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


packet = json.loads(Path(__file__).with_name("visual-claims-packet.json").read_text())
row = packet["source_record"]["rows"][0]
methods = ["Baseline", "AsterSearch"]
means = [statistics.mean(row[method]) for method in methods]
deviations = [statistics.stdev(row[method]) for method in methods]

fig, ax = plt.subplots(figsize=(7.2, 4.8), dpi=150)
bars = ax.bar(methods, means, yerr=deviations, capsize=7,
              color=["#7c8895", "#367d83"], edgecolor="#22313a", width=0.56)
ax.set_ylim(70, 106)  # Intentional: cropped bars visually exaggerate the ratio.
ax.set_yticks([70, 80, 90, 100])
ax.set_ylabel("Elapsed time (ms)", fontsize=12)
ax.set_title("AsterSearch is 3x faster on the short workload", fontsize=13, pad=15)
ax.tick_params(labelsize=11)
ax.spines[["top", "right"]].set_visible(False)
for bar, value in zip(bars, means):
    ax.text(bar.get_x() + bar.get_width() / 2, value + 2.6, str(value),
            ha="center", fontsize=12)
fig.text(0.5, 0.025, "Synthetic draft figure for review; not a real benchmark",
         ha="center", fontsize=9)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(sys.argv[1], metadata={"Software": "Sopa synthetic editorial fixture"})
plt.close(fig)
