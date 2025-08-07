# met

```text
CorrectionSet (schema v2)
Merged from metphicorr_pfmet_data_2018_ul.json.gz metphicorr_pfmet_mc_2018_ul.json.gz 
metphicorr_puppimet_data_2018_ul.json.gz metphicorr_puppimet_mc_2018_ul.json.gz
📂
├── 📈 pt_metphicorr_pfmet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 6, Formula: 2
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_pt (real)                                    │
│   │ Type 1 PFMET pt without XY corrections           │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_phi (real)                                   │
│   │ Type 1 PFMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ npvs (real)                                      │
│   │ Number of reconstructed primary vertices         │
│   │ Range: [-inf, inf), overflow ok                  │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ run (real)                                       │
│   │ Run number                                       │
│   │ Range: [0.0, 325274.0)                           │
│   ╰──────────────────────────────────────────────────╯
│   ╭───────────────── ◀ output ──────────────────╮
│   │ corrmet_pt (real)                           │
│   │ Type 1 PFMET pt with XY corrections applied │
│   ╰─────────────────────────────────────────────╯
├── 📈 phi_metphicorr_pfmet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 6, Formula: 2
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_pt (real)                                    │
│   │ Type 1 PFMET pt without XY corrections           │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_phi (real)                                   │
│   │ Type 1 PFMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ npvs (real)                                      │
│   │ Number of reconstructed primary vertices         │
│   │ Range: [-inf, inf), overflow ok                  │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ run (real)                                       │
│   │ Run number                                       │
│   │ Range: [0.0, 325274.0)                           │
│   ╰──────────────────────────────────────────────────╯
│   ╭────────────────────── ◀ output ───────────────────────╮
│   │ corrmet_phi (real)                                    │
│   │ Type 1 PFMET phi [-pi,pi] with XY corrections applied │
│   ╰───────────────────────────────────────────────────────╯
├── 📈 pt_metphicorr_pfmet_mc (v1)
│   No description
│   Node counts: Binning: 2, FormulaRef: 1, Formula: 1
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_pt (real)                                    │
│   │ Type 1 PFMET pt without XY corrections           │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_phi (real)                                   │
│   │ Type 1 PFMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ npvs (real)                                      │
│   │ Number of reconstructed primary vertices         │
│   │ Range: [-inf, inf), overflow ok                  │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ run (real)                                       │
│   │ Run number                                       │
│   │ Range: unused, overflow ok                       │
│   ╰──────────────────────────────────────────────────╯
│   ╭───────────────── ◀ output ──────────────────╮
│   │ corrmet_pt (real)                           │
│   │ Type 1 PFMET pt with XY corrections applied │
│   ╰─────────────────────────────────────────────╯
├── 📈 phi_metphicorr_pfmet_mc (v1)
│   No description
│   Node counts: Binning: 2, FormulaRef: 1, Formula: 1
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_pt (real)                                    │
│   │ Type 1 PFMET pt without XY corrections           │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ met_phi (real)                                   │
│   │ Type 1 PFMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                               │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ npvs (real)                                      │
│   │ Number of reconstructed primary vertices         │
│   │ Range: [-inf, inf), overflow ok                  │
│   ╰──────────────────────────────────────────────────╯
│   ╭──────────────────── ▶ input ─────────────────────╮
│   │ run (real)                                       │
│   │ Run number                                       │
│   │ Range: unused, overflow ok                       │
│   ╰──────────────────────────────────────────────────╯
│   ╭────────────────────── ◀ output ───────────────────────╮
│   │ corrmet_phi (real)                                    │
│   │ Type 1 PFMET phi [-pi,pi] with XY corrections applied │
│   ╰───────────────────────────────────────────────────────╯
├── 📈 pt_metphicorr_puppimet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 6, Formula: 2
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_pt (real)                                       │
│   │ Type 1 PuppiMET pt without XY corrections           │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_phi (real)                                      │
│   │ Type 1 PuppiMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ npvs (real)                                         │
│   │ Number of reconstructed primary vertices            │
│   │ Range: [-inf, inf), overflow ok                     │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ run (real)                                          │
│   │ Run number                                          │
│   │ Range: [0.0, 325274.0)                              │
│   ╰─────────────────────────────────────────────────────╯
│   ╭─────────────────── ◀ output ───────────────────╮
│   │ corrmet_pt (real)                              │
│   │ Type 1 PuppiMET pt with XY corrections applied │
│   ╰────────────────────────────────────────────────╯
├── 📈 phi_metphicorr_puppimet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 6, Formula: 2
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_pt (real)                                       │
│   │ Type 1 PuppiMET pt without XY corrections           │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_phi (real)                                      │
│   │ Type 1 PuppiMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ npvs (real)                                         │
│   │ Number of reconstructed primary vertices            │
│   │ Range: [-inf, inf), overflow ok                     │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ run (real)                                          │
│   │ Run number                                          │
│   │ Range: [0.0, 325274.0)                              │
│   ╰─────────────────────────────────────────────────────╯
│   ╭──────────────────────── ◀ output ────────────────────────╮
│   │ corrmet_phi (real)                                       │
│   │ Type 1 PuppiMET phi [-pi,pi] with XY corrections applied │
│   ╰──────────────────────────────────────────────────────────╯
├── 📈 pt_metphicorr_puppimet_mc (v1)
│   No description
│   Node counts: Binning: 2, FormulaRef: 1, Formula: 1
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_pt (real)                                       │
│   │ Type 1 PuppiMET pt without XY corrections           │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ met_phi (real)                                      │
│   │ Type 1 PuppiMET phi [-pi,pi] without XY corrections │
│   │ Range: [-inf, inf)                                  │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ npvs (real)                                         │
│   │ Number of reconstructed primary vertices            │
│   │ Range: [-inf, inf), overflow ok                     │
│   ╰─────────────────────────────────────────────────────╯
│   ╭────────────────────── ▶ input ──────────────────────╮
│   │ run (real)                                          │
│   │ Run number                                          │
│   │ Range: unused, overflow ok                          │
│   ╰─────────────────────────────────────────────────────╯
│   ╭─────────────────── ◀ output ───────────────────╮
│   │ corrmet_pt (real)                              │
│   │ Type 1 PuppiMET pt with XY corrections applied │
│   ╰────────────────────────────────────────────────╯
└── 📈 phi_metphicorr_puppimet_mc (v1)
    No description
    Node counts: Binning: 2, FormulaRef: 1, Formula: 1
    ╭────────────────────── ▶ input ──────────────────────╮
    │ met_pt (real)                                       │
    │ Type 1 PuppiMET pt without XY corrections           │
    │ Range: [-inf, inf)                                  │
    ╰─────────────────────────────────────────────────────╯
    ╭────────────────────── ▶ input ──────────────────────╮
    │ met_phi (real)                                      │
    │ Type 1 PuppiMET phi [-pi,pi] without XY corrections │
    │ Range: [-inf, inf)                                  │
    ╰─────────────────────────────────────────────────────╯
    ╭────────────────────── ▶ input ──────────────────────╮
    │ npvs (real)                                         │
    │ Number of reconstructed primary vertices            │
    │ Range: [-inf, inf), overflow ok                     │
    ╰─────────────────────────────────────────────────────╯
    ╭────────────────────── ▶ input ──────────────────────╮
    │ run (real)                                          │
    │ Run number                                          │
    │ Range: unused, overflow ok                          │
    ╰─────────────────────────────────────────────────────╯
    ╭──────────────────────── ◀ output ────────────────────────╮
    │ corrmet_phi (real)                                       │
    │ Type 1 PuppiMET phi [-pi,pi] with XY corrections applied │
    ╰──────────────────────────────────────────────────────────╯
```
