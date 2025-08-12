# Run3-23CSep23-Summer22-NanoAODv12

- Version: 20250117
- Repository: [cms-analysis-metadata/TAU/Run3-23CSep23-Summer22-NanoAODv12@20250117](https://gitlab.cern.ch/cms-analysis-metadata/TAU/Run3-23CSep23-Summer22-NanoAODv12/-/tree/20250117)
- CVMFS path: `/cvmfs/cms-griddata.cern.ch/cat/metadata/TAU/Run3-23CSep23-Summer22-NanoAODv12/20250117`

## tau_DeepTau2018v2p5_2023_preBPix

```text
CorrectionSet (schema v2)
Correction for simulated tau object, as recommended by the TauPOG for 
2023_preBPix; tau identification efficiency and fake rate scale factors 
(DeepTau2018v2p5, DeepTau2018v2p5VSe, DeepTau2018v2p5VSjet, 
DeepTau2018v2p5VSmu), tau energy scale, and tau trigger scale factors. For more 
info, please visit 
https://twiki.cern.ch/twiki/bin/viewauth/CMS/TauIDRecommendationForRun2 (This 
file was created on 16/01/2025)
📂
├── 📈 DeepTau2018v2p5VSe (v1)
│   e -> tau_h fake rate SFs for DeepTau2018v2p5
│   Node counts: Transform: 2, Category: 30, Binning: 8
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.5), overflow ok                                           │
│   │ has transform                                                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ dm (int)                                                                 │
│   │ Reconstructed tau decay mode: 0, 1, 10, 11                               │
│   │ Values: 0, 1, 10, 11                                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ genmatch (int)                                                           │
│   │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
│   │ = real tau                                                               │
│   │ Values: 0, 1                                                             │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ DeepTau2018v2p5 working point: VVLoose-Tight                             │
│   │ Values: Tight, VVLoose                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations: 'nom', 'up', 'down'                               │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────────── ◀ output ──────────╮
│   │ sf (real)                    │
│   │ DeepTau2018v2p5 scale factor │
│   ╰──────────────────────────────╯
├── 📈 DeepTau2018v2p5VSmu (v1)
│   mu -> tau_h fake rate SFs for DeepTau2018v2p5
│   Node counts: Transform: 2, Category: 22, Binning: 4
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ eta (real)                                                               │
│   │ Reconstructed tau eta                                                    │
│   │ Range: [0.0, 2.4), overflow ok                                           │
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
│   │ DeepTau2018v2p5 working point: VLoose-Tight                              │
│   │ Values: Loose, Medium, Tight, VLoose                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations: 'nom', 'up', 'down'                               │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────────── ◀ output ──────────╮
│   │ sf (real)                    │
│   │ DeepTau2018v2p5 scale factor │
│   ╰──────────────────────────────╯
├── 📈 DeepTau2018v2p5VSjet (v3)
│   DeepTau2018v2p5VSjet SFs: By default, use the DM-dependent SFs with the 'dm'
│   flag. For analyses sensitive to high pT taus (pT>140 GeV), use the 
│   DM-dependent SFs for pT<140 and pT-binned SF for pT>140 GeV with flag 'pt'. 
│   The nominal values of the SFs are stored in the 'default' field.
│   Node counts: Category: 232, Binning: 50
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [0.0, 5000.001), overflow ok                                      │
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
│   │ DeepTau2018v2p5VSjet working point: Loose-VVTight                        │
│   │ Values: Loose, Medium, Tight, VTight, VVTight                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp_VSe (string)                                                          │
│   │ DeepTau2018v2p5VSe working point: VVLoose-Tight                          │
│   │ Values: Tight, VVLoose                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations for the DM-binned SF:                              │
│   │ 'stat$i_dm$DM_up'/'stat$i_dm$DM_up' (stat. uncertainty for dm bin from   │
│   │ ith eigenvector $i=1,2 $DM=0,1,10,11) ,                                  │
│   │ 'syst_alleras_up'/'syst_alleras_down' (syst. uncertainty for low pT bins │
│   │ correlated by eras and DM-bins) , 'syst_$ERA_up'/'syst_$ERA_down' (syst. │
│   │ uncertainty for low pT bins uncorrelated by eras                         │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) ,                               │
│   │ 'syst_TES_$ERA_dm$DM_up'/'syst_TES_$ERA_$DM_down' (syst. uncertainty for │
│   │ low pT bins due to the tau energy scale uncorrelated by eras and DM      │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) $DM=0,1,10,11 ,                 │
│   │ Values: down, nom, stat_highpT_bin1_down, stat_highpT_bin1_up,           │
│   │ syst_highpT_down, syst_highpT_extrap_down, syst_highpT_extrap_up,        │
│   │ syst_highpT_up, up                                                       │
│   │ has default                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ flag (string)                                                            │
│   │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs                   │
│   │ Values: dm, pt                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────── ◀ output ─────────────╮
│   │ sf (real)                         │
│   │ DeepTau2018v2p5VSjet scale factor │
│   ╰───────────────────────────────────╯
├── 📈 DeepTau2018v2p5 (v3)
│   DeepTau2018v2p5 SFs: By default, use the DM-dependent SFs with the 'dm' 
│   flag. For analyses sensitive to high pT taus (pT>140 GeV), use the 
│   DM-dependent SFs for pT<140 and pT-binned SF for pT>140 GeV with flag 'pt'. 
│   The nominal values of the SFs are stored in the 'default' field.
│   Node counts: Category: 232, Binning: 50
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [0.0, 5000.001), overflow ok                                      │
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
│   │ DeepTau2018v2p5 working point: Loose-VVTight                             │
│   │ Values: Loose, Medium, Tight, VTight, VVTight                            │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp_VSe (string)                                                          │
│   │ DeepTau2018v2p5 working point: VVLoose-Tight                             │
│   │ Values: Tight, VVLoose                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations for the DM-binned SF:                              │
│   │ 'stat$i_dm$DM_up'/'stat$i_dm$DM_up' (stat. uncertainty for dm bin from   │
│   │ ith eigenvector $i=1,2 $DM=0,1,10,11) ,                                  │
│   │ 'syst_alleras_up'/'syst_alleras_down' (syst. uncertainty for low pT bins │
│   │ correlated by eras and DM-bins) , 'syst_$ERA_up'/'syst_$ERA_down' (syst. │
│   │ uncertainty for low pT bins uncorrelated by eras                         │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) ,                               │
│   │ 'syst_TES_$ERA_dm$DM_up'/'syst_TES_$ERA_$DM_down' (syst. uncertainty for │
│   │ low pT bins due to the tau energy scale uncorrelated by eras and DM      │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) $DM=0,1,10,11 ,                 │
│   │ Values: down, nom, stat_highpT_bin1_down, stat_highpT_bin1_up,           │
│   │ syst_highpT_down, syst_highpT_extrap_down, syst_highpT_extrap_up,        │
│   │ syst_highpT_up, up                                                       │
│   │ has default                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ flag (string)                                                            │
│   │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs                   │
│   │ Values: dm, pt                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────────── ◀ output ──────────╮
│   │ sf (real)                    │
│   │ DeepTau2018v2p5 scale factor │
│   ╰──────────────────────────────╯
├── 📈 tau_energy_scale (v1)
│   DM-dependent tau energy scale in 2023, to be applied to reconstructed tau_h 
│   Lorentz vector (pT, mass and energy) in simulated data
│   Node counts: Category: 242, Transform: 11, Binning: 50
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ pt (real)                                                                │
│   │ Reconstructed tau pT                                                     │
│   │ Range: [0.0, 5000.001), overflow ok                                      │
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
│   │ Tau ID: DeepTau2018v2p5                                                  │
│   │ Values: DeepTau2018v2p5                                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp (string)                                                              │
│   │ DeepTau2018v2p5VSjet working point: Loose-VTight                         │
│   │ Values: Loose, Medium, Tight, VTight                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp_VSe (string)                                                          │
│   │ DeepTau2018v2p5VSe working point: VVLoose-Tight                          │
│   │ Values: Tight, VVLoose                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations: 'nom', 'up', 'down'                               │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ────╮
│   │ tes (real)       │
│   │ tau energy scale │
│   ╰──────────────────╯
└── 📈 tau_trigger (v1)
    Tau Trigger SFs and efficiencies for {0} ditau, etau, mutau or triggers. 
    Ditauvbf trigger SF is only available for 2017 and 2018. To get the usual 
    DM-specific SF's, specify the DM, otherwise set DM to -1 to get the 
    inclusive SFs. Default corrections are set to SF's, if you require the input
    efficiencies, you can specify so in the corrtype input variable
    Node counts: Category: 593, Binning: 1440
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ pt (real)                                                                │
    │ tau pt                                                                   │
    │ Range: [24.59953, inf)                                                   │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ dm (int)                                                                 │
    │ tau decay mode (0, 1, 10, or 11, -1)                                     │
    │ Values: -1, 0, 1, 10, 11                                                 │
    │ has default                                                              │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ trigtype (string)                                                        │
    │ Type of trigger: 'ditau', 'etau', 'mutau', 'ditaujet'                    │
    │ Values: ditau, ditaujet, etau, mutau                                     │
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
