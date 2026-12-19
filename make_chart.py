import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
fig, axs = plt.subplots(3, 1, figsize=(8, 5.5), sharex=True)
for ax, key, name in zip(axs, ("nominal","low_supply_weak","high_supply_strong"), ("Nominal (1.05 V)","Low supply / weaker drive (0.945 V)","High supply / stronger drive (1.155 V)")):
    rows = list(csv.DictReader(open(Path("results") / (key+".csv"))))
    x = [float(r["time_s"])*1e9 for r in rows]
    ax.plot(x,[float(r["input_V"]) for r in rows],label="Input",color="#2466a6",linewidth=1.6)
    ax.plot(x,[float(r["output_V"]) for r in rows],label="Output",color="#bd4b22",linewidth=1.6)
    ax.set_title(name,loc="left",fontsize=10)
    ax.set_ylabel("V")
    ax.set_ylim(-.07,1.22)
    ax.grid(alpha=.2)
axs[0].legend(loc="upper right",ncol=2,fontsize=9)
axs[-1].set_xlabel("Time (ns)")
axs[-1].set_xlim(0,4)
fig.suptitle("Educational CMOS model — not SAED PDK measurements",fontsize=13)
fig.tight_layout()
plt.savefig("waveforms.svg",bbox_inches="tight")
