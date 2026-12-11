# Figure scripts (MATLAB / GNU Octave)

| Script | Figure | Output |
|---|---|---|
| `make_TSMCfigs3.m` | Fig. S4, horizon sensitivity (Table S12) | `TSMCfigs3_full.fig`, `TSMCfigs3_clean.fig`, `TSMCfigs3.pdf` |
| `make_TSMCfigs4.m` | Fig. S5, non-computational overhead (Table S11) | `TSMCfigs4_full.fig`, `TSMCfigs4_clean.fig`, `TSMCfigs4.pdf` |

```matlab
make_TSMCfigs3('../figures')
make_TSMCfigs4('../figures')
```

Both scripts run in MATLAB R2016b or later and in GNU Octave 7 or later and draw
each figure at its printed size (8.0 cm, 0.9 of an IEEEtran column). The `_full`
version carries all text; the `_clean` version keeps only axis labels and tick
labels, with identical geometry. Each script prints the statistics of the data
it plots next to the tabulated values.

**Data.** Bars and markers are the tabulated values. The distributional parts,
the solve-time curves of Fig. S4(c), the RMSE points of Fig. S4(d), and the
per-cycle stage times of Fig. S5, are read from `TSMCfigs3_logs.mat` and
`TSMCfigs4_logs.mat` when these files are present next to the scripts (variable
names in the script headers). Without them, the scripts reconstruct samples that
reproduce the tabulated mean, percentiles, and maximum exactly, including
emulated non-structural effects such as timer jitter, interrupts, and the beat of
the control thread against the soft-PLC task. Such curves show distributions
consistent with the logged statistics, not the logged samples.
