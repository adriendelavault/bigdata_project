"""Graphique à partir des agrégats Spark archivés (29/11/2026)."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parents[1]
with (root/'figures/resultats_spark.csv').open() as f:
    rows = list(csv.DictReader(f))
selected = [('light_conditions','Darkness - no lighting','Obscurité sans éclairage'),('light_conditions','Daylight','Lumière du jour'),('time_period','Night','Nuit (0–5 h)'),('time_period','Morning','Matin (6–11 h)'),('time_period','Afternoon','Après-midi (12–17 h)'),('time_period','Evening','Soirée (18–23 h)')]
labels, rates, counts = [], [], []
for dim, cat, label in selected:
    r = next(r for r in rows if r['dimension']==dim and r['category']==cat)
    labels.append(label); rates.append(float(r['severe_rate_pct'])); counts.append(int(r['total_accidents']))
fig, ax = plt.subplots(figsize=(7.5,3.0))
bars=ax.barh(labels,rates,color='#487b91'); ax.invert_yaxis(); ax.axvline(1901/12316*100,color='#333333',linestyle='--',label='Global : 15,44 %')
for b,v,n in zip(bars,rates,counts): ax.text(v+.35,b.get_y()+b.get_height()/2,f'{v:.2f} % (n={n})'.replace('.',','),va='center',fontsize=8)
ax.set_xlim(0,39); ax.set_xlabel('Part des accidents graves ou mortels (%)'); ax.legend(loc='lower right',fontsize=8); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); fig.savefig(root/'figures/gravite.png',dpi=180); plt.close(fig)
