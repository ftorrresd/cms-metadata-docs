# jetvetomaps

```text
CorrectionSet (schema v2)
These are the jet veto maps for ['Summer19UL18_V1']. The recommended veto maps to be applied to both
data and MC for analysis is 'jetvetomap'.
📂
└── 📈 Summer19UL18_V1 (v2)
    These are the jet veto maps showing regions with an excess of jets (hot zones) and lack of jets 
    (cold zones). Using the phi-symmetry of the CMS detector, these areas with detector and or 
    calibration issues can be pinpointed.
    Node counts: Category: 1, MultiBinning: 5
    ╭───────────────────────────────────────── ▶ input ─────────────────────────────────────────╮
    │ type (string)                                                                             │
    │ name of the type of veto map. The recommended map for analyses is 'jetvetomap'.           │
    │ Values: jetvetomap, jetvetomap_all, jetvetomap_hbp2m1, jetvetomap_hem1516, jetvetomap_hot │
    ╰───────────────────────────────────────────────────────────────────────────────────────────╯
    ╭───────────────────────────────────────── ▶ input ─────────────────────────────────────────╮
    │ eta (real)                                                                                │
    │ jet eta                                                                                   │
    │ Range: [-5.191, 5.191), overflow ok                                                       │
    ╰───────────────────────────────────────────────────────────────────────────────────────────╯
    ╭───────────────────────────────────────── ▶ input ─────────────────────────────────────────╮
    │ phi (real)                                                                                │
    │ jet phi                                                                                   │
    │ Range: [-3.1415926536, 3.1415926536), overflow ok                                         │
    ╰───────────────────────────────────────────────────────────────────────────────────────────╯
    ╭───────────────────────────── ◀ output ─────────────────────────────╮
    │ vetomaps (real)                                                    │
    │ Non-zero value for (eta, phi) indicates that the region is vetoed. │
    ╰────────────────────────────────────────────────────────────────────╯
```
