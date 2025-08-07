# jet_jerc_old

```text
CorrectionSet (schema v2)
No description
📂
├── 📈 Summer19UL18_RunA_V5_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunA_V5_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunA_V5_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunA_V5_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunB_V5_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunB_V5_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunB_V5_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunB_V5_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunC_V5_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunC_V5_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunC_V5_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunC_V5_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunD_V5_DATA_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunD_V5_DATA_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunD_V5_DATA_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_RunD_V5_DATA_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 37
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_L1FastJet_AK4PFchs (v2)
│   L1FastJet for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_L2Relative_AK4PFchs (v2)
│   L2Relative for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 83
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_L3Absolute_AK4PFchs (v2)
│   L3Absolute for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_L2L3Residual_AK4PFchs (v2)
│   L2L3Residual for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.191, 5.191), overflow ok                                                          │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_AbsoluteStat_AK4PFchs (v2)
│   AbsoluteStat for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_AbsoluteScale_AK4PFchs (v2)
│   AbsoluteScale for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_AbsoluteSample_AK4PFchs (v2)
│   AbsoluteSample for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_AbsoluteFlavMap_AK4PFchs (v2)
│   AbsoluteFlavMap for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_AbsoluteMPFBias_AK4PFchs (v2)
│   AbsoluteMPFBias for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Fragmentation_AK4PFchs (v2)
│   Fragmentation for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SinglePionECAL_AK4PFchs (v2)
│   SinglePionECAL for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SinglePionHCAL_AK4PFchs (v2)
│   SinglePionHCAL for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorQCD_AK4PFchs (v2)
│   FlavorQCD for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TimePtEta_AK4PFchs (v2)
│   TimePtEta for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeJEREC1_AK4PFchs (v2)
│   RelativeJEREC1 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeJEREC2_AK4PFchs (v2)
│   RelativeJEREC2 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeJERHF_AK4PFchs (v2)
│   RelativeJERHF for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativePtBB_AK4PFchs (v2)
│   RelativePtBB for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativePtEC1_AK4PFchs (v2)
│   RelativePtEC1 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativePtEC2_AK4PFchs (v2)
│   RelativePtEC2 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativePtHF_AK4PFchs (v2)
│   RelativePtHF for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeBal_AK4PFchs (v2)
│   RelativeBal for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeSample_AK4PFchs (v2)
│   RelativeSample for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeFSR_AK4PFchs (v2)
│   RelativeFSR for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeStatFSR_AK4PFchs (v2)
│   RelativeStatFSR for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeStatEC_AK4PFchs (v2)
│   RelativeStatEC for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_RelativeStatHF_AK4PFchs (v2)
│   RelativeStatHF for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpDataMC_AK4PFchs (v2)
│   PileUpDataMC for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpPtRef_AK4PFchs (v2)
│   PileUpPtRef for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpPtBB_AK4PFchs (v2)
│   PileUpPtBB for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpPtEC1_AK4PFchs (v2)
│   PileUpPtEC1 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpPtEC2_AK4PFchs (v2)
│   PileUpPtEC2 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpPtHF_AK4PFchs (v2)
│   PileUpPtHF for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpMuZero_AK4PFchs (v2)
│   PileUpMuZero for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_PileUpEnvelope_AK4PFchs (v2)
│   PileUpEnvelope for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalPileUp_AK4PFchs (v2)
│   SubTotalPileUp for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalRelative_AK4PFchs (v2)
│   SubTotalRelative for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalPt_AK4PFchs (v2)
│   SubTotalPt for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalScale_AK4PFchs (v2)
│   SubTotalScale for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalAbsolute_AK4PFchs (v2)
│   SubTotalAbsolute for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_SubTotalMC_AK4PFchs (v2)
│   SubTotalMC for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Total_AK4PFchs (v2)
│   Total for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TotalNoFlavor_AK4PFchs (v2)
│   TotalNoFlavor for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TotalNoTime_AK4PFchs (v2)
│   TotalNoTime for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TotalNoFlavorNoTime_AK4PFchs (v2)
│   TotalNoFlavorNoTime for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorZJet_AK4PFchs (v2)
│   FlavorZJet for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorPhotonJet_AK4PFchs (v2)
│   FlavorPhotonJet for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorPureGluon_AK4PFchs (v2)
│   FlavorPureGluon for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorPureQuark_AK4PFchs (v2)
│   FlavorPureQuark for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorPureCharm_AK4PFchs (v2)
│   FlavorPureCharm for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_FlavorPureBottom_AK4PFchs (v2)
│   FlavorPureBottom for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TimeRunA_AK4PFchs (v2)
│   TimeRunA for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TimeRunB_AK4PFchs (v2)
│   TimeRunB for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TimeRunC_AK4PFchs (v2)
│   TimeRunC for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_TimeRunD_AK4PFchs (v2)
│   TimeRunD for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_CorrelationGroupMPFInSitu_AK4PFchs (v2)
│   CorrelationGroupMPFInSitu for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_CorrelationGroupIntercalibration_AK4PFchs (v2)
│   CorrelationGroupIntercalibration for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_CorrelationGroupbJES_AK4PFchs (v2)
│   CorrelationGroupbJES for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_CorrelationGroupFlavor_AK4PFchs (v2)
│   CorrelationGroupFlavor for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_CorrelationGroupUncorrelated_AK4PFchs (v2)
│   CorrelationGroupUncorrelated for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_FlavorQCD_AK4PFchs (v2)
│   Regrouped_FlavorQCD for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_RelativeBal_AK4PFchs (v2)
│   Regrouped_RelativeBal for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_HF_AK4PFchs (v2)
│   Regrouped_HF for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_BBEC1_AK4PFchs (v2)
│   Regrouped_BBEC1 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_EC2_AK4PFchs (v2)
│   Regrouped_EC2 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_Absolute_AK4PFchs (v2)
│   Regrouped_Absolute for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_Absolute_2018_AK4PFchs (v2)
│   Regrouped_Absolute_2018 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_HF_2018_AK4PFchs (v2)
│   Regrouped_HF_2018 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_EC2_2018_AK4PFchs (v2)
│   Regrouped_EC2_2018 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_RelativeSample_2018_AK4PFchs (v2)
│   Regrouped_RelativeSample_2018 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_BBEC1_2018_AK4PFchs (v2)
│   Regrouped_BBEC1_2018 for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_V5_MC_Regrouped_Total_AK4PFchs (v2)
│   Regrouped_Total for AK4PFchs jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-5.4, 5.4), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_JRV2_MC_PtResolution_AK4PFchs (v2)
│   PtResolution for AK4PFchs jets, created from Summer19UL18_JRV2_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 27, Formula: 183
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   │ Range: [-4.7, 4.7), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ Range: [-inf, inf), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   │ Range: [0.0, 90.0), overflow ok                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL18_JRV2_MC_ScaleFactor_AK4PFchs (v2)
│   ScaleFactor for AK4PFchs jets, created from Summer19UL18_JRV2_MC by using 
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
├── 📈📈 Summer19UL18_RunA_V5_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭─────────────────── 🔢 stack ────────────────────╮
│   │ Summer19UL18_RunA_V5_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL18_RunA_V5_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL18_RunA_V5_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL18_RunA_V5_DATA_L2L3Residual_AK4PFchs │
│   ╰─────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ updated by stack using (*)                                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
├── 📈📈 Summer19UL18_RunB_V5_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭─────────────────── 🔢 stack ────────────────────╮
│   │ Summer19UL18_RunB_V5_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL18_RunB_V5_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL18_RunB_V5_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL18_RunB_V5_DATA_L2L3Residual_AK4PFchs │
│   ╰─────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ updated by stack using (*)                                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
├── 📈📈 Summer19UL18_RunC_V5_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭─────────────────── 🔢 stack ────────────────────╮
│   │ Summer19UL18_RunC_V5_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL18_RunC_V5_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL18_RunC_V5_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL18_RunC_V5_DATA_L2L3Residual_AK4PFchs │
│   ╰─────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ updated by stack using (*)                                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
├── 📈📈 Summer19UL18_RunD_V5_DATA_L1L2L3Res_AK4PFchs
│   compound correction for AK4PFchs created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭─────────────────── 🔢 stack ────────────────────╮
│   │ Summer19UL18_RunD_V5_DATA_L1FastJet_AK4PFchs    │
│   │ Summer19UL18_RunD_V5_DATA_L2Relative_AK4PFchs   │
│   │ Summer19UL18_RunD_V5_DATA_L3Absolute_AK4PFchs   │
│   │ Summer19UL18_RunD_V5_DATA_L2L3Residual_AK4PFchs │
│   ╰─────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetA (real)                                                                                  │
│   │ area of the jet                                                                              │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetEta (real)                                                                                │
│   │ pseudorapidity of the jet                                                                    │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ JetPt (real)                                                                                 │
│   │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
│   │ applied)                                                                                     │
│   │ updated by stack using (*)                                                                   │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
│   │ Rho (real)                                                                                   │
│   │ energy density rho (as measure of PU)                                                        │
│   ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
│   ╭────── ◀ output ───────╮
│   │ correction (real)     │
│   │ No description        │
│   │ Update operation: (*) │
│   ╰───────────────────────╯
└── 📈📈 Summer19UL18_V5_MC_L1L2L3Res_AK4PFchs
    compound correction for AK4PFchs created from Summer19UL18_V5_MC by using 
    https://gitlab.cern.ch/cms-jetmet/jerc2json
    ╭──────────────── 🔢 stack ────────────────╮
    │ Summer19UL18_V5_MC_L1FastJet_AK4PFchs    │
    │ Summer19UL18_V5_MC_L2Relative_AK4PFchs   │
    │ Summer19UL18_V5_MC_L3Absolute_AK4PFchs   │
    │ Summer19UL18_V5_MC_L2L3Residual_AK4PFchs │
    ╰──────────────────────────────────────────╯
    ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
    │ JetA (real)                                                                                  │
    │ area of the jet                                                                              │
    ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
    ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
    │ JetEta (real)                                                                                │
    │ pseudorapidity of the jet                                                                    │
    ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
    ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
    │ JetPt (real)                                                                                 │
    │ pT of the jet before specific correction (for JER and uncertainties: after all corrections   │
    │ applied)                                                                                     │
    │ updated by stack using (*)                                                                   │
    ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
    ╭────────────────────────────────────────── ▶ input ───────────────────────────────────────────╮
    │ Rho (real)                                                                                   │
    │ energy density rho (as measure of PU)                                                        │
    ╰──────────────────────────────────────────────────────────────────────────────────────────────╯
    ╭────── ◀ output ───────╮
    │ correction (real)     │
    │ No description        │
    │ Update operation: (*) │
    ╰───────────────────────╯
```
