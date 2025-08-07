# jmar

```text
CorrectionSet (schema v2)
Merged from Toptagging/UL18_Toptagging.json PUJetID/UL2018_PUJetID.json 
ParticleNet/2018_ParticleNet_Top.json ParticleNet/2018_ParticleNet_W.json
📂
├── 📈 Top_tagging_PUPPI_FullyMerged (v1)
│   Scale factor for Top tagging algorithm
│   Node counts: Category: 4, Binning: 66
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ eta (real)                                                                                   │
│   │ eta of the jet                                                                               │
│   │ Range: [-2.5, 2.5)                                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ pt (real)                                                                                    │
│   │ pT of the jet                                                                                │
│   │ Range: [200.0, inf)                                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ systematic (string)                                                                          │
│   │ systematics: nom, up, down                                                                   │
│   │ Values: down, nom, up                                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ workingpoint (string)                                                                        │
│   │ Working point of the tagger you use : wp0p38_vt[_btag](tau32<0.38, vt, mis = 0.001),         │
│   │ wp0p47_t[_btag](tau32<0.47, t, mis = 0.005), wp0p52_m[_btag](tau32<0.52, m, mis = 0.010),    │
│   │ wp0p61_l[_btag](tau32<0.61, l, mis = 0.025), wp0p69_vl[_btag](tau32<0.69, vl, mis = 0.050),  │
│   │ HOTVR(tau32<0.56),  (from https://twiki.cern.ch/twiki/bin/view/CMS/JetTopTagging)            │
│   │ Values: HOTVR, wp0p38_vt, wp0p38_vt_btag, wp0p47_t, wp0p47_t_btag, wp0p52_m, wp0p52_m_btag,  │
│   │ wp0p61_l, wp0p61_l_btag, wp0p69_vl, wp0p69_vl_btag                                           │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 Top_tagging_PUPPI_NotMerged (v1)
│   Scale factor for Top tagging algorithm
│   Node counts: Category: 4, Binning: 66
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ eta (real)                                                                                   │
│   │ eta of the jet                                                                               │
│   │ Range: [-2.5, 2.5)                                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ pt (real)                                                                                    │
│   │ pT of the jet                                                                                │
│   │ Range: [200.0, inf)                                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ systematic (string)                                                                          │
│   │ systematics: nom, up, down                                                                   │
│   │ Values: down, nom, up                                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ workingpoint (string)                                                                        │
│   │ Working point of the tagger you use : wp0p38_vt[_btag](tau32<0.38, vt, mis = 0.001),         │
│   │ wp0p47_t[_btag](tau32<0.47, t, mis = 0.005), wp0p52_m[_btag](tau32<0.52, m, mis = 0.010),    │
│   │ wp0p61_l[_btag](tau32<0.61, l, mis = 0.025), wp0p69_vl[_btag](tau32<0.69, vl, mis = 0.050),  │
│   │ HOTVR(tau32<0.56),  (from https://twiki.cern.ch/twiki/bin/view/CMS/JetTopTagging)            │
│   │ Values: HOTVR, wp0p38_vt, wp0p38_vt_btag, wp0p47_t, wp0p47_t_btag, wp0p52_m, wp0p52_m_btag,  │
│   │ wp0p61_l, wp0p61_l_btag, wp0p69_vl, wp0p69_vl_btag                                           │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 PUJetID_eff (v1)
│   Scale factor for PUJetID algorithm 80(80), 90(90) and 99(95)% efficiency for eta<2.5(>2.5) for 
│   quark jets
│   Node counts: Category: 5, Binning: 180
│   ╭─────────────────── ▶ input ────────────────────╮ ╭────────────── ▶ input ──────────────╮
│   │ eta (real)                                     │ │ pt (real)                           │
│   │ eta of the jet                                 │ │ pT of the jet                       │
│   │ Range: [-5.833333333333333, 5.833333333333334) │ │ Range: [12.5, 57.5)                 │
│   ╰────────────────────────────────────────────────╯ ╰─────────────────────────────────────╯
│   ╭─────────────────── ▶ input ────────────────────╮ ╭────────────── ▶ input ──────────────╮
│   │ systematic (string)                            │ │ workingpoint (string)               │
│   │ systematics: nom, up, down, MCEff              │ │ Working point of the tagger you use │
│   │ Values: MCEff, down, nom, up                   │ │ Values: L, M, T                     │
│   ╰────────────────────────────────────────────────╯ ╰─────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 ParticleNet_Top_Nominal (v1)
│   Scale factor for ParticleNet algorithm (Nominal) for particle Top. Note: for Top tagger 
│   available versions are: Nominal
│   Node counts: Category: 4, Binning: 18
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ eta (real)                                                       │
│   │ eta of the jet                                                   │
│   │ Range: [-2.5, 2.5)                                               │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ pt (real)                                                        │
│   │ pT of the jet                                                    │
│   │ Range: [300.0, 1200.0)                                           │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ systematic (string)                                              │
│   │ systematics: nom, up, down                                       │
│   │ Values: down, nom, up                                            │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ workingpoint (string)                                            │
│   │ Working point of the tagger you use (QCD misidentification rate) │
│   │ Values: 0p1, 0p5, 1p0                                            │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 ParticleNet_W_Nominal (v1)
│   Scale factor for ParticleNet algorithm (Nominal) for particle W. Note: for W tagger available 
│   versions are: Nominal, MD
│   Node counts: Category: 4, Binning: 18
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ eta (real)                                                       │
│   │ eta of the jet                                                   │
│   │ Range: [-2.5, 2.5)                                               │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ pt (real)                                                        │
│   │ pT of the jet                                                    │
│   │ Range: [200.0, 800.0)                                            │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ systematic (string)                                              │
│   │ systematics: nom, up, down                                       │
│   │ Values: down, nom, up                                            │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ workingpoint (string)                                            │
│   │ Working point of the tagger you use (QCD misidentification rate) │
│   │ Values: 0p5, 1p0, 5p0                                            │
│   ╰──────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
└── 📈 ParticleNet_W_MD (v1)
    Scale factor for ParticleNet algorithm (mass decorrelated) for particle W. Note: for W tagger 
    available versions are: Nominal, MD
    Node counts: Category: 4, Binning: 18
    ╭──────────────────────────── ▶ input ─────────────────────────────╮
    │ eta (real)                                                       │
    │ eta of the jet                                                   │
    │ Range: [-2.5, 2.5)                                               │
    ╰──────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────── ▶ input ─────────────────────────────╮
    │ pt (real)                                                        │
    │ pT of the jet                                                    │
    │ Range: [200.0, 800.0)                                            │
    ╰──────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────── ▶ input ─────────────────────────────╮
    │ systematic (string)                                              │
    │ systematics: nom, up, down                                       │
    │ Values: down, nom, up                                            │
    ╰──────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────── ▶ input ─────────────────────────────╮
    │ workingpoint (string)                                            │
    │ Working point of the tagger you use (QCD misidentification rate) │
    │ Values: 0p5, 1p0, 2p5                                            │
    ╰──────────────────────────────────────────────────────────────────╯
    ╭─── ◀ output ───╮
    │ weight (real)  │
    │ No description │
    ╰────────────────╯
```
