# Run2-2017-EOY17-NanoAODv6

- Version: 20240701
- Repository: [cms-analysis-metadata/TAU/Run2-2017-EOY17-NanoAODv6@20240701](https://gitlab.cern.ch/cms-analysis-metadata/TAU/Run2-2017-EOY17-NanoAODv6/-/tree/20240701)
- CVMFS path: `/cvmfs/cms-griddata.cern.ch/cat/metadata/TAU/Run2-2017-EOY17-NanoAODv6/20240701`

## tau

```text
CorrectionSet (schema v2)
Correction for simulated tau object, as recommended by the TauPOG for 
2017ReReco; tau identification efficiency and fake rate scale factors 
(DeepTau2017v2p1VSe, DeepTau2017v2p1VSjet, DeepTau2017v2p1VSmu, MVAoldDM2017v2, 
antiEleMVA6, antiMu3), tau energy scale, and tau trigger scale factors. For more
info, please visit 
https://twiki.cern.ch/twiki/bin/viewauth/CMS/TauIDRecommendationForRun2 (This 
file was created on 19/05/2021)
📂
├── 📈 DeepTau2017v2p1VSe (v0)
│   e -> tau_h fake rate SFs for DeepTau2017v2p1VSe
│   Node counts: Transform: 2, Category: 23, Binning: 7
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.3), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 1                                                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ DeepTau2017v2p1VSe working point: VVLoose-VVTight                        │
│   │ Values: Loose, Medium, Tight, VLoose, VTight, VVLoose, VVTight           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 DeepTau2017v2p1VSmu (v0)
│   mu -> tau_h fake rate SFs for DeepTau2017v2p1VSmu
│   Node counts: Transform: 2, Category: 22, Binning: 4
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.3), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 2                                                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ DeepTau2017v2p1VSmu working point: VLoose-Tight                          │
│   │ Values: Loose, Medium, Tight, VLoose                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 antiEleMVA6 (v0)
│   e -> tau_h fake rate SFs for antiEleMVA6
│   Node counts: Transform: 2, Category: 17, Binning: 5
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.3), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 1                                                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ antiEleMVA6 working point: VLoose-VTight                                 │
│   │ Values: Loose, Medium, Tight, VLoose, VTight                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 antiMu3 (v0)
│   mu -> tau_h fake rate SFs for antiMu3
│   Node counts: Transform: 2, Category: 12, Binning: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.3), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 2                                                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ antiMu3 working point: Loose-Tight                                       │
│   │ Values: Loose, Tight                                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 DeepTau2017v2p1VSjet (v0)
│   DeepTau2017v2p1VSjet SFs: By default, use the pT-dependent SFs with the 'pt'
│   flag. For analyses with the ditau triggers with offline pT > 40 GeV, use the
│   DM-dependent SFs with flag 'dm'.
│   Node counts: Category: 109, Binning: 8, Formula: 16
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ dm (int)                                                                 │
│   │ Reconstructed tau decay mode: 0, 1, 2, 10, 11                            │
│   │ Values: 0, 1, 2, 10, 11                                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 1, 2, 3, 4, 5, 6                                              │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ DeepTau2017v2p1VSjet working point: VVVLoose-VVTight                     │
│   │ Values: Loose, Medium, Tight, VLoose, VTight, VVLoose, VVTight, VVVLoose │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic 'nom', 'up', 'down'                                           │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ flag (string)                                                            │
│   │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs (pT > 40 GeV)     │
│   │ Values: dm, pt                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 MVAoldDM2017v2 (v0)
│   MVAoldDM2017v2 SFs: By default, use the pT-dependent SFs with the 'pt' flag.
│   For analyses with the ditau triggers with offline pT > 40 GeV, use the 
│   DM-dependent SFs with flag 'dm'.
│   Node counts: Category: 83, Binning: 6, Formula: 12
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ dm (int)                                                                 │
│   │ Reconstructed tau decay mode: 0, 1, 2, 10, 11                            │
│   │ Values: 0, 1, 2, 10, 11                                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 1, 2, 3, 4, 5, 6                                              │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ MVAoldDM2017v2 working point: VLoose-VVTight                             │
│   │ Values: Loose, Medium, Tight, VLoose, VTight, VVTight                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic 'nom', 'up', 'down'                                           │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ flag (string)                                                            │
│   │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs (pT > 40 GeV)     │
│   │ Values: dm, pt                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 tau_energy_scale (v0)
│   DM-dependent tau energy scale in 2017ReReco, to be applied to reconstructed 
│   tau_h Lorentz vector (pT, mass and energy) in simulated data
│   Node counts: Category: 31, Transform: 8, Binning: 26, Formula: 20
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.5), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ dm (int)                                                                 │
│   │ Reconstructed tau decay mode: 0, 1, 2, 10, 11                            │
│   │ Values: 0, 1, 2, 10, 11                                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 1, 2, 5, 6                                                       │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ id (string)                                                              │
│   │ Tau ID: MVAoldDM2017v2, DeepTau2017v2p1                                  │
│   │ Values: DeepTau2017v2p1, MVAoldDM2017v2                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
└── 📈 tau_trigger (v0)
    Tau Trigger SFs and efficiencies for {0} ditau, etau, mutau or ditauvbf 
    triggers. Ditauvbf trigger SF is only available for 2017 and 2018. To get 
    the usual DM-specific SF's, specify the DM, otherwise set DM to -1 to get 
    the inclusive SFs. Default corrections are set to SF's, if you require the 
    input efficiencies, you can specify so in the corrtype input variable
    Node counts: Category: 569, Binning: 1368, Transform: 24
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ pt (real)                                                                │
    │ tau pt                                                                   │
    │ Range: [20.0, inf)                                                       │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ dm (int)                                                                 │
    │ tau decay mode (0, 1, 10, or 11, -1)                                     │
    │ Values: -1, 0, 1, 10, 11                                                 │
    │ has default                                                              │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ trigtype (string)                                                        │
    │ Type of trigger: 'ditau', 'etau', 'mutau', 'ditauvbf                     │
    │ Values: ditau, ditauvbf, etau, mutau                                     │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ wp (string)                                                              │
    │ DeepTauVSjet WP: VVVLoose-VVTight                                        │
    │ Values: Loose, Medium, Tight, VLoose, VTight, VVLoose, VVTight, VVVLoose │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ corrtype (string)                                                        │
    │ Type of information: 'eff_data', 'eff_mc', 'sf'                          │
    │ Values: eff_data, eff_mc, sf                                             │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ syst (string)                                                            │
    │ systematic 'nom', 'up', 'down'                                           │
    │ Values: down, nom, up                                                    │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭─── ◀ output ───╮
    │ weight (real)  │
    │ No description │
    ╰────────────────╯
```
