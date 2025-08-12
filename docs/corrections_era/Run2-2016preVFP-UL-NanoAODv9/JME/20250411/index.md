# Run2-2016preVFP-UL-NanoAODv9

- Version: 20250411
- Repository: [cms-analysis-metadata/JME/Run2-2016preVFP-UL-NanoAODv9@20250411](https://gitlab.cern.ch/cms-analysis-metadata/JME/Run2-2016preVFP-UL-NanoAODv9/-/tree/20250411)
- CVMFS path: `/cvmfs/cms-griddata.cern.ch/cat/metadata/JME/Run2-2016preVFP-UL-NanoAODv9/20250411`

## fatJet_jerc

```text
CorrectionSet (schema v2)
No description
📂
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL16APV_RunBCD_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL16APV_RunBCD_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL16APV_RunBCD_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from 
│   Summer19UL16APV_RunBCD_V7_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL16APV_RunEF_V7_DATA by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL16APV_RunEF_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL16APV_RunEF_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL16APV_RunEF_V7_DATA
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteStat_AK8PFPuppi (v2)
│   AbsoluteStat for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteScale_AK8PFPuppi (v2)
│   AbsoluteScale for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteFlavMap_AK8PFPuppi (v2)
│   AbsoluteFlavMap for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteMPFBias_AK8PFPuppi (v2)
│   AbsoluteMPFBias for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Fragmentation_AK8PFPuppi (v2)
│   Fragmentation for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionECAL_AK8PFPuppi (v2)
│   SinglePionECAL for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionHCAL_AK8PFPuppi (v2)
│   SinglePionHCAL for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorQCD_AK8PFPuppi (v2)
│   FlavorQCD for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimePtEta_AK8PFPuppi (v2)
│   TimePtEta for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC1_AK8PFPuppi (v2)
│   RelativeJEREC1 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC2_AK8PFPuppi (v2)
│   RelativeJEREC2 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJERHF_AK8PFPuppi (v2)
│   RelativeJERHF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtBB_AK8PFPuppi (v2)
│   RelativePtBB for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC1_AK8PFPuppi (v2)
│   RelativePtEC1 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC2_AK8PFPuppi (v2)
│   RelativePtEC2 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtHF_AK8PFPuppi (v2)
│   RelativePtHF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeBal_AK8PFPuppi (v2)
│   RelativeBal for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeSample_AK8PFPuppi (v2)
│   RelativeSample for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeFSR_AK8PFPuppi (v2)
│   RelativeFSR for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatFSR_AK8PFPuppi (v2)
│   RelativeStatFSR for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatEC_AK8PFPuppi (v2)
│   RelativeStatEC for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatHF_AK8PFPuppi (v2)
│   RelativeStatHF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpDataMC_AK8PFPuppi (v2)
│   PileUpDataMC for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtRef_AK8PFPuppi (v2)
│   PileUpPtRef for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtBB_AK8PFPuppi (v2)
│   PileUpPtBB for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC1_AK8PFPuppi (v2)
│   PileUpPtEC1 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC2_AK8PFPuppi (v2)
│   PileUpPtEC2 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtHF_AK8PFPuppi (v2)
│   PileUpPtHF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpMuZero_AK8PFPuppi (v2)
│   PileUpMuZero for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpEnvelope_AK8PFPuppi (v2)
│   PileUpEnvelope for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPileUp_AK8PFPuppi (v2)
│   SubTotalPileUp for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalRelative_AK8PFPuppi (v2)
│   SubTotalRelative for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPt_AK8PFPuppi (v2)
│   SubTotalPt for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalScale_AK8PFPuppi (v2)
│   SubTotalScale for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalAbsolute_AK8PFPuppi (v2)
│   SubTotalAbsolute for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalMC_AK8PFPuppi (v2)
│   SubTotalMC for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Total_AK8PFPuppi (v2)
│   Total for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavor_AK8PFPuppi (v2)
│   TotalNoFlavor for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoTime_AK8PFPuppi (v2)
│   TotalNoTime for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavorNoTime_AK8PFPuppi (v2)
│   TotalNoFlavorNoTime for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorZJet_AK8PFPuppi (v2)
│   FlavorZJet for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPhotonJet_AK8PFPuppi (v2)
│   FlavorPhotonJet for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureGluon_AK8PFPuppi (v2)
│   FlavorPureGluon for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureQuark_AK8PFPuppi (v2)
│   FlavorPureQuark for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureCharm_AK8PFPuppi (v2)
│   FlavorPureCharm for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureBottom_AK8PFPuppi (v2)
│   FlavorPureBottom for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunBCD_AK8PFPuppi (v2)
│   TimeRunBCD for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunEF_AK8PFPuppi (v2)
│   TimeRunEF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunGH_AK8PFPuppi (v2)
│   TimeRunGH for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupMPFInSitu_AK8PFPuppi (v2)
│   CorrelationGroupMPFInSitu for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupIntercalibration_AK8PFPuppi (v2)
│   CorrelationGroupIntercalibration for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupbJES_AK8PFPuppi (v2)
│   CorrelationGroupbJES for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupFlavor_AK8PFPuppi (v2)
│   CorrelationGroupFlavor for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupUncorrelated_AK8PFPuppi (v2)
│   CorrelationGroupUncorrelated for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_FlavorQCD_AK8PFPuppi (v2)
│   Regrouped_FlavorQCD for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_RelativeBal_AK8PFPuppi (v2)
│   Regrouped_RelativeBal for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_HF_AK8PFPuppi (v2)
│   Regrouped_HF for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_BBEC1_AK8PFPuppi (v2)
│   Regrouped_BBEC1 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_EC2_AK8PFPuppi (v2)
│   Regrouped_EC2 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Absolute_AK8PFPuppi (v2)
│   Regrouped_Absolute for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_BBEC1_2016_AK8PFPuppi (v2)
│   Regrouped_BBEC1_2016 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_EC2_2016_AK8PFPuppi (v2)
│   Regrouped_EC2_2016 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Absolute_2016_AK8PFPuppi (v2)
│   Regrouped_Absolute_2016 for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_HF_2016_AK8PFPuppi (v2)
│   Regrouped_HF_2016 for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_RelativeSample_2016_AK8PFPuppi (v2)
│   Regrouped_RelativeSample_2016 for AK8PFPuppi jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Total_AK8PFPuppi (v2)
│   Regrouped_Total for AK8PFPuppi jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer20UL16APV_JRV3_MC_PtResolution_AK8PFPuppi (v2)
│   PtResolution for AK8PFPuppi jets, created from Summer20UL16APV_JRV3_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [0.0, 90.0), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer20UL16APV_JRV3_MC_ScaleFactor_AK8PFPuppi (v2)
│   ScaleFactor for AK8PFPuppi jets, created from Summer20UL16APV_JRV3_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Category: 28
│   ╭────────────── ▶ input ──────────────╮ ╭───────── ▶ input ──────────╮
│   │ JetEta (real)                       │ │ systematic (string)        │
│   │ pseudorapidity of the jet           │ │ systematics: nom, up, down │
│   │ Range: [-5.191, 5.191), overflow ok │ │ Values: down, nom, up      │
│   ╰─────────────────────────────────────╯ ╰────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈📈 Summer19UL16APV_RunBCD_V7_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from 
│   Summer19UL16APV_RunBCD_V7_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭─────────────────────── 🔢 stack ───────────────────────╮
│   │ Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK8PFPuppi │
│   ╰────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ updated by stack using (*)                                               │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
├── 📈📈 Summer19UL16APV_RunEF_V7_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from 
│   Summer19UL16APV_RunEF_V7_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭────────────────────── 🔢 stack ───────────────────────╮
│   │ Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK8PFPuppi │
│   ╰───────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ updated by stack using (*)                                               │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
└── 📈📈 Summer19UL16APV_V7_MC_L1L2L3Res_AK8PFPuppi
    compound correction for AK8PFPuppi created from Summer19UL16APV_V7_MC by 
    using https://gitlab.cern.ch/cms-jetmet/jerc2json
    ╭────────────────── 🔢 stack ───────────────────╮
    │ Summer19UL16APV_V7_MC_L1FastJet_AK8PFPuppi    │
    │ Summer19UL16APV_V7_MC_L2Relative_AK8PFPuppi   │
    │ Summer19UL16APV_V7_MC_L3Absolute_AK8PFPuppi   │
    │ Summer19UL16APV_V7_MC_L2L3Residual_AK8PFPuppi │
    ╰───────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetA (real)                                                              │
    │ area of the jet                                                          │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetEta (real)                                                            │
    │ pseudorapidity of the jet                                                │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetPt (real)                                                             │
    │ pT of the jet before specific correction (for JER and uncertainties:     │
    │ after all corrections applied)                                           │
    │ updated by stack using (*)                                               │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ Rho (real)                                                               │
    │ energy density rho (as measure of PU)                                    │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭────── ◀ output ───────╮
    │ correction (real)     │
    │ No description        │
    │ Update operation: (*) │
    ╰───────────────────────╯
```

## jet_jerc

```text
CorrectionSet (schema v2)
No description
📂
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL16APV_RunBCD_V7_DATA by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL16APV_RunBCD_V7_DATA by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL16APV_RunBCD_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL16APV_RunEF_V7_DATA by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL16APV_RunEF_V7_DATA by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL16APV_RunEF_V7_DATA by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL16APV_RunEF_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteStat_AK4PFchs (v2)
│   AbsoluteStat for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteScale_AK4PFchs (v2)
│   AbsoluteScale for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteFlavMap_AK4PFchs (v2)
│   AbsoluteFlavMap for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteMPFBias_AK4PFchs (v2)
│   AbsoluteMPFBias for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Fragmentation_AK4PFchs (v2)
│   Fragmentation for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionECAL_AK4PFchs (v2)
│   SinglePionECAL for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionHCAL_AK4PFchs (v2)
│   SinglePionHCAL for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorQCD_AK4PFchs (v2)
│   FlavorQCD for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimePtEta_AK4PFchs (v2)
│   TimePtEta for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC1_AK4PFchs (v2)
│   RelativeJEREC1 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC2_AK4PFchs (v2)
│   RelativeJEREC2 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJERHF_AK4PFchs (v2)
│   RelativeJERHF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtBB_AK4PFchs (v2)
│   RelativePtBB for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC1_AK4PFchs (v2)
│   RelativePtEC1 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC2_AK4PFchs (v2)
│   RelativePtEC2 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtHF_AK4PFchs (v2)
│   RelativePtHF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeBal_AK4PFchs (v2)
│   RelativeBal for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeSample_AK4PFchs (v2)
│   RelativeSample for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeFSR_AK4PFchs (v2)
│   RelativeFSR for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatFSR_AK4PFchs (v2)
│   RelativeStatFSR for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatEC_AK4PFchs (v2)
│   RelativeStatEC for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatHF_AK4PFchs (v2)
│   RelativeStatHF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpDataMC_AK4PFchs (v2)
│   PileUpDataMC for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtRef_AK4PFchs (v2)
│   PileUpPtRef for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtBB_AK4PFchs (v2)
│   PileUpPtBB for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC1_AK4PFchs (v2)
│   PileUpPtEC1 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC2_AK4PFchs (v2)
│   PileUpPtEC2 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtHF_AK4PFchs (v2)
│   PileUpPtHF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpMuZero_AK4PFchs (v2)
│   PileUpMuZero for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpEnvelope_AK4PFchs (v2)
│   PileUpEnvelope for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPileUp_AK4PFchs (v2)
│   SubTotalPileUp for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalRelative_AK4PFchs (v2)
│   SubTotalRelative for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPt_AK4PFchs (v2)
│   SubTotalPt for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalScale_AK4PFchs (v2)
│   SubTotalScale for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalAbsolute_AK4PFchs (v2)
│   SubTotalAbsolute for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalMC_AK4PFchs (v2)
│   SubTotalMC for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Total_AK4PFchs (v2)
│   Total for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavor_AK4PFchs (v2)
│   TotalNoFlavor for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoTime_AK4PFchs (v2)
│   TotalNoTime for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavorNoTime_AK4PFchs (v2)
│   TotalNoFlavorNoTime for AK4PFchs jets, created from Summer19UL16APV_V7_MC by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorZJet_AK4PFchs (v2)
│   FlavorZJet for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPhotonJet_AK4PFchs (v2)
│   FlavorPhotonJet for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureGluon_AK4PFchs (v2)
│   FlavorPureGluon for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureQuark_AK4PFchs (v2)
│   FlavorPureQuark for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureCharm_AK4PFchs (v2)
│   FlavorPureCharm for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureBottom_AK4PFchs (v2)
│   FlavorPureBottom for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunBCD_AK4PFchs (v2)
│   TimeRunBCD for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunEF_AK4PFchs (v2)
│   TimeRunEF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunGH_AK4PFchs (v2)
│   TimeRunGH for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupMPFInSitu_AK4PFchs (v2)
│   CorrelationGroupMPFInSitu for AK4PFchs jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupIntercalibration_AK4PFchs (v2)
│   CorrelationGroupIntercalibration for AK4PFchs jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupbJES_AK4PFchs (v2)
│   CorrelationGroupbJES for AK4PFchs jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupFlavor_AK4PFchs (v2)
│   CorrelationGroupFlavor for AK4PFchs jets, created from Summer19UL16APV_V7_MC
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupUncorrelated_AK4PFchs (v2)
│   CorrelationGroupUncorrelated for AK4PFchs jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_FlavorQCD_AK4PFchs (v2)
│   Regrouped_FlavorQCD for AK4PFchs jets, created from Summer19UL16APV_V7_MC by
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_RelativeBal_AK4PFchs (v2)
│   Regrouped_RelativeBal for AK4PFchs jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_HF_AK4PFchs (v2)
│   Regrouped_HF for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_BBEC1_AK4PFchs (v2)
│   Regrouped_BBEC1 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_EC2_AK4PFchs (v2)
│   Regrouped_EC2 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Absolute_AK4PFchs (v2)
│   Regrouped_Absolute for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_BBEC1_2016_AK4PFchs (v2)
│   Regrouped_BBEC1_2016 for AK4PFchs jets, created from Summer19UL16APV_V7_MC 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_EC2_2016_AK4PFchs (v2)
│   Regrouped_EC2_2016 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Absolute_2016_AK4PFchs (v2)
│   Regrouped_Absolute_2016 for AK4PFchs jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_HF_2016_AK4PFchs (v2)
│   Regrouped_HF_2016 for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_RelativeSample_2016_AK4PFchs (v2)
│   Regrouped_RelativeSample_2016 for AK4PFchs jets, created from 
│   Summer19UL16APV_V7_MC by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Regrouped_Total_AK4PFchs (v2)
│   Regrouped_Total for AK4PFchs jets, created from Summer19UL16APV_V7_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer20UL16APV_JRV3_MC_PtResolution_AK4PFchs (v2)
│   PtResolution for AK4PFchs jets, created from Summer20UL16APV_JRV3_MC by 
│   using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   │ Range: [0.0, 90.0), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer20UL16APV_JRV3_MC_ScaleFactor_AK4PFchs (v2)
│   ScaleFactor for AK4PFchs jets, created from Summer20UL16APV_JRV3_MC by using
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Category: 28
│   ╭────────────── ▶ input ──────────────╮ ╭───────── ▶ input ──────────╮
│   │ JetEta (real)                       │ │ systematic (string)        │
│   │ pseudorapidity of the jet           │ │ systematics: nom, up, down │
│   │ Range: [-5.191, 5.191), overflow ok │ │ Values: down, nom, up      │
│   ╰─────────────────────────────────────╯ ╰────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈📈 Summer19UL16APV_RunBCD_V7_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL16APV_RunBCD_V7_DATA
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭────────────────────── 🔢 stack ──────────────────────╮
│   │ Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK4PFchs │
│   ╰──────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ updated by stack using (*)                                               │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
├── 📈📈 Summer19UL16APV_RunEF_V7_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL16APV_RunEF_V7_DATA 
│   by using https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭───────────────────── 🔢 stack ──────────────────────╮
│   │ Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK4PFchs │
│   ╰─────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetA (real)                                                              │
│   │ area of the jet                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER and uncertainties:     │
│   │ after all corrections applied)                                           │
│   │ updated by stack using (*)                                               │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ Rho (real)                                                               │
│   │ energy density rho (as measure of PU)                                    │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
└── 📈📈 Summer19UL16APV_V7_MC_L1L2L3Res_AK4PFchs
    compound correction for AK4PFchs created from Summer19UL16APV_V7_MC by using
    https://gitlab.cern.ch/cms-jetmet/jerc2json
    ╭───────────────── 🔢 stack ──────────────────╮
    │ Summer19UL16APV_V7_MC_L1FastJet_AK4PFchs    │
    │ Summer19UL16APV_V7_MC_L2Relative_AK4PFchs   │
    │ Summer19UL16APV_V7_MC_L3Absolute_AK4PFchs   │
    │ Summer19UL16APV_V7_MC_L2L3Residual_AK4PFchs │
    ╰─────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetA (real)                                                              │
    │ area of the jet                                                          │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetEta (real)                                                            │
    │ pseudorapidity of the jet                                                │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ JetPt (real)                                                             │
    │ pT of the jet before specific correction (for JER and uncertainties:     │
    │ after all corrections applied)                                           │
    │ updated by stack using (*)                                               │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ Rho (real)                                                               │
    │ energy density rho (as measure of PU)                                    │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭────── ◀ output ───────╮
    │ correction (real)     │
    │ No description        │
    │ Update operation: (*) │
    ╰───────────────────────╯
```

## jetvetomaps

```text
CorrectionSet (schema v2)
These are the jet veto maps for ['Summer19UL16_V1']. The recommended veto maps 
to be applied to both data and MC for analysis is 'jetvetomap'.
📂
└── 📈 Summer19UL16_V1 (v2)
    These are the jet veto maps showing regions with an excess of jets (hot 
    zones) and lack of jets (cold zones). Using the phi-symmetry of the CMS 
    detector, these areas with detector and or calibration issues can be 
    pinpointed.
    Node counts: Category: 1, MultiBinning: 7
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ type (string)                                                            │
    │ name of the type of veto map. The recommended map for analyses is        │
    │ 'jetvetomap'.                                                            │
    │ Values: jetvetomap, jetvetomap_all, jetvetomap_hbm2, jetvetomap_hbp12,   │
    │ jetvetomap_hot, jetvetomap_mc, jetvetomap_qie11                          │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ eta (real)                                                               │
    │ jet eta                                                                  │
    │ Range: [-5.191, 5.191), overflow ok                                      │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
    │ phi (real)                                                               │
    │ jet phi                                                                  │
    │ Range: [-3.1415926536, 3.1415926536), overflow ok                        │
    ╰──────────────────────────────────────────────────────────────────────────╯
    ╭───────────────────────────── ◀ output ─────────────────────────────╮
    │ vetomaps (real)                                                    │
    │ Non-zero value for (eta, phi) indicates that the region is vetoed. │
    ╰────────────────────────────────────────────────────────────────────╯
```

## jmar

```text
CorrectionSet (schema v2)
Merged from PUJetID/UL2016APV_PUJetID.json 
ParticleNet/2016-RunFGH_ParticleNet_Top.json 
ParticleNet/2016-RunFGH_ParticleNet_W.json
📂
├── 📈 PUJetID_eff (v1)
│   Scale factor for PUJetID algorithm 80(80), 90(90) and 99(95)% efficiency for
│   eta<2.5(>2.5) for quark jets
│   Node counts: Category: 5, Binning: 180
│   ╭─────────────────── ▶ input ────────────────────╮
│   │ eta (real)                                     │
│   │ eta of the jet                                 │
│   │ Range: [-5.833333333333333, 5.833333333333334) │
│   ╰────────────────────────────────────────────────╯
│   ╭─────────────────── ▶ input ────────────────────╮
│   │ pt (real)                                      │
│   │ pT of the jet                                  │
│   │ Range: [12.5, 57.5)                            │
│   ╰────────────────────────────────────────────────╯
│   ╭─────────────────── ▶ input ────────────────────╮
│   │ systematic (string)                            │
│   │ systematics: nom, up, down, MCEff              │
│   │ Values: MCEff, down, nom, up                   │
│   ╰────────────────────────────────────────────────╯
│   ╭─────────────────── ▶ input ────────────────────╮
│   │ workingpoint (string)                          │
│   │ Working point of the tagger you use            │
│   │ Values: L, M, T                                │
│   ╰────────────────────────────────────────────────╯
│   ╭─── ◀ output ───╮
│   │ weight (real)  │
│   │ No description │
│   ╰────────────────╯
├── 📈 ParticleNet_Top_Nominal (v1)
│   Scale factor for ParticleNet algorithm (Nominal) for particle Top. Note: for
│   Top tagger available versions are: Nominal
│   Node counts: Category: 4, Binning: 18
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ eta (real)                                                       │
│   │ eta of the jet                                                   │
│   │ Range: [-2.4, 2.4)                                               │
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
│   Scale factor for ParticleNet algorithm (Nominal) for particle W. Note: for W
│   tagger available versions are: Nominal, MD
│   Node counts: Category: 4, Binning: 18
│   ╭──────────────────────────── ▶ input ─────────────────────────────╮
│   │ eta (real)                                                       │
│   │ eta of the jet                                                   │
│   │ Range: [-2.4, 2.4)                                               │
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
    Scale factor for ParticleNet algorithm (mass decorrelated) for particle W. 
    Note: for W tagger available versions are: Nominal, MD
    Node counts: Category: 4, Binning: 18
    ╭──────────────────────────── ▶ input ─────────────────────────────╮
    │ eta (real)                                                       │
    │ eta of the jet                                                   │
    │ Range: [-2.4, 2.4)                                               │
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

## met

```text
CorrectionSet (schema v2)
Merged from metphicorr_pfmet_data_2016pre_ul.json.gz 
metphicorr_pfmet_mc_2016pre_ul.json.gz 
metphicorr_puppimet_data_2016pre_ul.json.gz 
metphicorr_puppimet_mc_2016pre_ul.json.gz
📂
├── 📈 pt_metphicorr_pfmet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 12, Formula: 2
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
│   │ Range: [0.0, 278771.0)                           │
│   ╰──────────────────────────────────────────────────╯
│   ╭───────────────── ◀ output ──────────────────╮
│   │ corrmet_pt (real)                           │
│   │ Type 1 PFMET pt with XY corrections applied │
│   ╰─────────────────────────────────────────────╯
├── 📈 phi_metphicorr_pfmet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 12, Formula: 2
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
│   │ Range: [0.0, 278771.0)                           │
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
│   Node counts: Binning: 3, FormulaRef: 12, Formula: 2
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
│   │ Range: [0.0, 278771.0)                              │
│   ╰─────────────────────────────────────────────────────╯
│   ╭─────────────────── ◀ output ───────────────────╮
│   │ corrmet_pt (real)                              │
│   │ Type 1 PuppiMET pt with XY corrections applied │
│   ╰────────────────────────────────────────────────╯
├── 📈 phi_metphicorr_puppimet_data (v1)
│   No description
│   Node counts: Binning: 3, FormulaRef: 12, Formula: 2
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
│   │ Range: [0.0, 278771.0)                              │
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
