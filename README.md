# Anatomy of an AI Day

Salah Zaoui · Data Visualization · TokWatt v0.1.0

One coding session accounts for 91.8% of a simulated developer day at published central rates. Its share falls to 19.0% with a 41 Wh session and five 34 Wh reasoning answers. The profile ranking also changes when each study gets one vote.

## Explore

Open index.html directly or publish the repository root with GitHub Pages or Vercel. Use the arrow keys to advance. The #presentation, #dashboard and #myday fragments open the corresponding views. The sensitivity lab holds 15 short chats fixed while varying two other rates. My AI day exports the central calculation as CSV.

Import Anatomy_of_an_AI_Day.ipynb in Kaggle and run all cells. Attach the ten CSVs together or use the embedded copy. The existing HTML renderer uses online Plotly scripts by default. If the CDN is blocked, set PLOTLY_INLINE = True in setup and rerun. Notebook maps may require network access. The standalone website includes map geometry.

Before publishing, replace YOUR-USERNAME/tokwatt-day-lab in the first Markdown cell with your repository path. Update the Vercel address if hosting elsewhere.

## Reproduce the comparison

Python 3.9+ with the standard library suffices for the CLI. Run from the repository root.

```sh
python daylab.py
python daylab.py --grid Poland --workload creator.json
python -m unittest -v
```

Use creator.json as a template. Keys are task IDs in data/task_defaults.csv. Each count represents a complete functional unit. Exclude chats already counted inside a session. Avoid combining nested day and session totals.

The CLI contrasts published task defaults with the median of per-source medians of harmonised reference rows. The notebook additionally reconstructs unrounded row medians. Inputs carry different study conditions and reporting scopes. Neither weighting estimates population usage. Grid emissions equal daily Wh divided by 1,000 times annual average g CO₂e/kWh at the serving location.

The three CSVs in results are notebook outputs. The HTML is a snapshot. Editing the CSVs does not automatically rebuild the site.

## Credits

[Abderaouf Bahi, TokWatt v0.1.0](https://github.com/AraoufBh/tokwatt) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Ten original CSVs are unchanged. The visualisations, profiles and sensitivity calculations are derived analyses. See DATA-LICENSE and data/sources.csv. The HTML includes Plotly.js under MIT and [Plotly world geometry](https://cdn.plot.ly/un/world_110m.json).
