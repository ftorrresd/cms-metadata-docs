# Run2-2018-UL-NanoAODv9

- Version: latest
- Repository: [cms-analysis-metadata/TAU/Run2-2018-UL-NanoAODv9@latest](https://gitlab.cern.ch/cms-analysis-metadata/TAU/Run2-2018-UL-NanoAODv9/-/tree/latest)
- CVMFS path: `/cvmfs/cms-griddata.cern.ch/cat/TAU/Run2-2018-UL-NanoAODv9/latest`

## tau

```text
CorrectionSet (schema v2)
Correction for simulated tau object, as recommended by the TauPOG for UL2018; 
tau identification efficiency and fake rate scale factors (DeepTau2017v2p1VSe, 
DeepTau2017v2p1VSjet, DeepTau2017v2p1VSmu), tau energy scale, and tau trigger 
scale factors. For more info, please visit 
https://twiki.cern.ch/twiki/bin/viewauth/CMS/TauIDRecommendationForRun2 (This 
file was created on 12/05/2023)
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
│   ╭─────────── ◀ output ────────────╮
│   │ sf (real)                       │
│   │ DeepTau2017v2p1VSe scale factor │
│   ╰─────────────────────────────────╯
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
│   ╭──────────── ◀ output ────────────╮
│   │ sf (real)                        │
│   │ DeepTau2017v2p1VSmu scale factor │
│   ╰──────────────────────────────────╯
├── 📈 DeepTau2017v2p1VSjet (v2)
│   DeepTau2017v2p1VSjet SFs: By default, use the pT-dependent SFs with the 'pt'
│   flag. For analyses with the ditau triggers, use the DM-dependent SFs with 
│   flag 'dm'. The nominal values of the SFs are stored in the 'default' field.
│   Node counts: Category: 149, Binning: 8, Formula: 472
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
│   │ DeepTau2017v2p1VSjet working point: Loose-VTight                         │
│   │ Values: Loose, Medium, Tight, VTight                                     │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ wp_VSe (string)                                                          │
│   │ DeepTau2017v2p1VSe working point: VVLoose-Tight                          │
│   │ Values: Tight, VVLoose                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variations for the pT-binned SF: 'up'/'down' (the total       │
│   │ uncertainty) , 'stat_ptbin1_up'/'stat_ptbin1_down' (stat. uncertainty    │
│   │ for 20<pt<25 bin) , 'stat_ptbin2_up'/'stat_ptbin2_down' (stat.           │
│   │ uncertainty for 25<pt<30 bin) , 'stat_ptbin3_up'/'stat_ptbin3_down'      │
│   │ (stat. uncertainty for 30<pt<35 bin) ,                                   │
│   │ 'stat_ptbin4_up'/'stat_ptbin4_down' (stat. uncertainty for 35<pt<40 bin) │
│   │ , 'stat_ptbin5_up'/'stat_ptbin5_down' (stat. uncertainty for 40<pt<50    │
│   │ bin) , 'stat_ptbin6_up'/'stat_ptbin6_down' (stat. uncertainty for        │
│   │ 50<pt<60 bin) , 'stat_ptbin7_up'/'stat_ptbin7_down' (stat. uncertainty   │
│   │ for 60<pt<80 bin) , 'stat_ptbin8_up'/'stat_ptbin8_down' (stat.           │
│   │ uncertainty for 80<pt<100 bin) , 'stat_ptbin9_up'/'stat_ptbin9_down'     │
│   │ (stat. uncertainty for 100<pt<140 bin) ,                                 │
│   │ 'syst_alleras_up'/'syst_alleras_down' (syst. uncertainty for low pT bins │
│   │ correlated by eras) , 'syst_$ERA_up'/'syst_$ERA_down' (syst. uncertainty │
│   │ for low pT bins uncorrelated by eras                                     │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) ,                               │
│   │ 'stat_highpT_bin1_up'/'stat_highpT_bin1_down' (stat. uncertainty for     │
│   │ 140<pt<200 bin) , 'stat_highpT_bin2_up'/'stat_highpT_bin2_down' (stat.   │
│   │ uncertainty for pt>200 bin) , 'syst_highpT_up'/'syst_highpT_down' (syst. │
│   │ uncertainty for high pT bins correlated by eras) ,                       │
│   │ 'syst_highpT_extrap_up'/'syst_highpT_extrap_down' (syst. uncertainty to  │
│   │ account for the extrapolation of SF from measured pT regions to higher   │
│   │ pT regions correlated by eras) , Systematic variations for the DM-binned │
│   │ SF: 'stat$i_dm$DM_up'/'stat$i_dm$DM_up' (stat. uncertainty for dm bin    │
│   │ from ith eigenvector $i=1,2 $DM=0,1,10,11) ,                             │
│   │ 'syst_alleras_up'/'syst_alleras_down' (syst. uncertainty for low pT bins │
│   │ correlated by eras and DM-bins) , 'syst_$ERA_up'/'syst_$ERA_down' (syst. │
│   │ uncertainty for low pT bins uncorrelated by eras                         │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) ,                               │
│   │ 'syst_$ERA_dm$DM_up'/'syst_$ERA_$DM_down' (syst. uncertainty for low pT  │
│   │ bins uncorrelated by eras and DM                                         │
│   │ $ERA=2016_preVFP,2016_postVFP,2017,2018) $DM=0,1,10,11 ,                 │
│   │ Values: down, stat1_dm0_down, stat1_dm0_up, stat1_dm10_down,             │
│   │ stat1_dm10_up, stat1_dm11_down, stat1_dm11_up, stat1_dm1_down,           │
│   │ stat1_dm1_up, stat2_dm0_down, stat2_dm0_up, stat2_dm10_down,             │
│   │ stat2_dm10_up, stat2_dm11_down, stat2_dm11_up, stat2_dm1_down,           │
│   │ stat2_dm1_up, stat_highpT_bin1_down, stat_highpT_bin1_up,                │
│   │ stat_highpT_bin2_down, stat_highpT_bin2_up, stat_ptbin1_down,            │
│   │ stat_ptbin1_up, stat_ptbin2_down, stat_ptbin2_up, stat_ptbin3_down,      │
│   │ stat_ptbin3_up, stat_ptbin4_down, stat_ptbin4_up, stat_ptbin5_down,      │
│   │ stat_ptbin5_up, stat_ptbin6_down, stat_ptbin6_up, stat_ptbin7_down,      │
│   │ stat_ptbin7_up, stat_ptbin8_down, stat_ptbin8_up, stat_ptbin9_down,      │
│   │ stat_ptbin9_up, syst_2018_dm0_down, syst_2018_dm0_up,                    │
│   │ syst_2018_dm10_down, syst_2018_dm10_up, syst_2018_dm11_down,             │
│   │ syst_2018_dm11_up, syst_2018_dm1_down, syst_2018_dm1_up, syst_2018_down, │
│   │ syst_2018_up, syst_alleras_down, syst_alleras_up, syst_highpT_down,      │
│   │ syst_highpT_extrap_down, syst_highpT_extrap_up, syst_highpT_up, up       │
│   │ has default                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ flag (string)                                                            │
│   │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs                   │
│   │ Values: dm, pt                                                           │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────── ◀ output ─────────────╮
│   │ sf (real)                         │
│   │ DeepTau2017v2p1VSjet scale factor │
│   ╰───────────────────────────────────╯
├── 📈 tau_energy_scale (v0)
│   DM-dependent tau energy scale in UL2018, to be applied to reconstructed 
│   tau_h Lorentz vector (pT, mass and energy) in simulated data
│   Node counts: Category: 16, Transform: 4, Binning: 13, Formula: 10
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
│   │ Tau ID: DeepTau2017v2p1                                                  │
│   │ Values: DeepTau2017v2p1                                                  │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ syst (string)                                                            │
│   │ Systematic variation: 'nom', 'up', 'down'                                │
│   │ Values: down, nom, up                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ────╮
│   │ tes (real)       │
│   │ tau energy scale │
│   ╰──────────────────╯
└── 📈 tau_trigger (v0)
    Tau Trigger SFs and efficiencies for {0} ditau, etau, mutau or ditauvbf 
    triggers. Ditauvbf trigger SF is only available for 2017 and 2018. To get 
    the usual DM-specific SF's, specify the DM, otherwise set DM to -1 to get 
    the inclusive SFs. Default corrections are set to SF's, if you require the 
    input efficiencies, you can specify so in the corrtype input variable
    Node counts: Category: 373, Transform: 72, Binning: 864
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ pt (real)                                                                │
    │ tau pt                                                                   │
    │ Range: [24.59953, inf)                                                   │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ dm (int)                                                                 │
    │ tau decay mode (0, 1, 10, or 11, -1)                                     │
    │ Values: -1, 0, 1, 10                                                     │
    │ has default                                                              │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ trigtype (string)                                                        │
    │ Type of trigger: 'ditau', 'etau', 'mutau', 'ditauvbf                     │
    │ Values: ditau, etau, mutau                                               │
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

## tau_embed

```text
CorrectionSet (schema v2)
No description
📂
└── 📈 test_DeepTau2017v2p1VSjet_pt-dm (v0)
    DeepTau2017v2p1VSjet SFs: By default, use the pT-dependent SFs with the 'pt'
    flag. For analyses with the ditau triggers with offline pT > 40 GeV, use the
    DM-dependent SFs with flag 'dm'.
    Node counts: Category: 229, Binning: 16, Formula: 32
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ pt (real)                                                                │
    │ Reconstructed tau pT                                                     │
    │ Range: [-inf, inf), overflow ok                                          │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ dm (int)                                                                 │
    │ Reconstructed tau decay mode: 0, 1, 2, 10, 11                            │
    │ Values: 0, 1, 2, 10, 11                                                  │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ genmatch (int)                                                           │
    │ genmatch: 0 or 6 = unmatched or jet, 1 or 3 = electron, 2 or 4 = muon, 5 │
    │ = real tau                                                               │
    │ Values: 0, 1, 2, 3, 4, 5, 6                                              │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ wp (string)                                                              │
    │ DeepTau2017v2p1VSjet working point: VVVLoose-VVTight                     │
    │ Values: Loose, Medium, Tight, VLoose, VTight, VVLoose, VVTight, VVVLoose │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ wp_VSe (string)                                                          │
    │ DeepTau2017v2p1VSe working point: VVLoose-Tight                          │
    │ Values: Tight, VVLoose                                                   │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ syst (string)                                                            │
    │ Systematic variations: 'nom', 'up', 'down'                               │
    │ Values: down, nom, up                                                    │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ flag (string)                                                            │
    │ Flag: 'pt' = pT-dependent SFs, 'dm' = DM-dependent SFs (pT > 40 GeV)     │
    │ Values: dm, pt                                                           │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────── ◀ output ─────────────╮
    │ sf (real)                         │
    │ DeepTau2017v2p1VSjet scale factor │
    ╰───────────────────────────────────╯
```
