# fatJet_jerc

```text
CorrectionSet (schema v2)
No description
📂
├── 📈 Summer19UL18_RunA_V5_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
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
├── 📈 Summer19UL18_RunA_V5_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL18_RunA_V5_DATA by using 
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
├── 📈 Summer19UL18_RunA_V5_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL18_RunA_V5_DATA by using 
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
├── 📈 Summer19UL18_RunA_V5_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL18_RunA_V5_DATA by using 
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
├── 📈 Summer19UL18_RunB_V5_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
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
├── 📈 Summer19UL18_RunB_V5_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL18_RunB_V5_DATA by using 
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
├── 📈 Summer19UL18_RunB_V5_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL18_RunB_V5_DATA by using 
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
├── 📈 Summer19UL18_RunB_V5_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL18_RunB_V5_DATA by using 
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
├── 📈 Summer19UL18_RunC_V5_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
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
├── 📈 Summer19UL18_RunC_V5_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL18_RunC_V5_DATA by using 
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
├── 📈 Summer19UL18_RunC_V5_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL18_RunC_V5_DATA by using 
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
├── 📈 Summer19UL18_RunC_V5_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL18_RunC_V5_DATA by using 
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
├── 📈 Summer19UL18_RunD_V5_DATA_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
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
├── 📈 Summer19UL18_RunD_V5_DATA_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL18_RunD_V5_DATA by using 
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
├── 📈 Summer19UL18_RunD_V5_DATA_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL18_RunD_V5_DATA by using 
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
├── 📈 Summer19UL18_RunD_V5_DATA_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL18_RunD_V5_DATA by using 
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
├── 📈 Summer19UL18_V5_MC_L1FastJet_AK8PFPuppi (v2)
│   L1FastJet for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   Node counts: Binning: 1, Formula: 2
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
├── 📈 Summer19UL18_V5_MC_L2Relative_AK8PFPuppi (v2)
│   L2Relative for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_L3Absolute_AK8PFPuppi (v2)
│   L3Absolute for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_L2L3Residual_AK8PFPuppi (v2)
│   L2L3Residual for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_AbsoluteStat_AK8PFPuppi (v2)
│   AbsoluteStat for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_AbsoluteScale_AK8PFPuppi (v2)
│   AbsoluteScale for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_AbsoluteSample_AK8PFPuppi (v2)
│   AbsoluteSample for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_AbsoluteFlavMap_AK8PFPuppi (v2)
│   AbsoluteFlavMap for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_AbsoluteMPFBias_AK8PFPuppi (v2)
│   AbsoluteMPFBias for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Fragmentation_AK8PFPuppi (v2)
│   Fragmentation for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SinglePionECAL_AK8PFPuppi (v2)
│   SinglePionECAL for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SinglePionHCAL_AK8PFPuppi (v2)
│   SinglePionHCAL for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorQCD_AK8PFPuppi (v2)
│   FlavorQCD for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TimePtEta_AK8PFPuppi (v2)
│   TimePtEta for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeJEREC1_AK8PFPuppi (v2)
│   RelativeJEREC1 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeJEREC2_AK8PFPuppi (v2)
│   RelativeJEREC2 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeJERHF_AK8PFPuppi (v2)
│   RelativeJERHF for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativePtBB_AK8PFPuppi (v2)
│   RelativePtBB for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativePtEC1_AK8PFPuppi (v2)
│   RelativePtEC1 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativePtEC2_AK8PFPuppi (v2)
│   RelativePtEC2 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativePtHF_AK8PFPuppi (v2)
│   RelativePtHF for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeBal_AK8PFPuppi (v2)
│   RelativeBal for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeSample_AK8PFPuppi (v2)
│   RelativeSample for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeFSR_AK8PFPuppi (v2)
│   RelativeFSR for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeStatFSR_AK8PFPuppi (v2)
│   RelativeStatFSR for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeStatEC_AK8PFPuppi (v2)
│   RelativeStatEC for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_RelativeStatHF_AK8PFPuppi (v2)
│   RelativeStatHF for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpDataMC_AK8PFPuppi (v2)
│   PileUpDataMC for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpPtRef_AK8PFPuppi (v2)
│   PileUpPtRef for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpPtBB_AK8PFPuppi (v2)
│   PileUpPtBB for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpPtEC1_AK8PFPuppi (v2)
│   PileUpPtEC1 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpPtEC2_AK8PFPuppi (v2)
│   PileUpPtEC2 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpPtHF_AK8PFPuppi (v2)
│   PileUpPtHF for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpMuZero_AK8PFPuppi (v2)
│   PileUpMuZero for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_PileUpEnvelope_AK8PFPuppi (v2)
│   PileUpEnvelope for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalPileUp_AK8PFPuppi (v2)
│   SubTotalPileUp for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalRelative_AK8PFPuppi (v2)
│   SubTotalRelative for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalPt_AK8PFPuppi (v2)
│   SubTotalPt for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalScale_AK8PFPuppi (v2)
│   SubTotalScale for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalAbsolute_AK8PFPuppi (v2)
│   SubTotalAbsolute for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_SubTotalMC_AK8PFPuppi (v2)
│   SubTotalMC for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Total_AK8PFPuppi (v2)
│   Total for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TotalNoFlavor_AK8PFPuppi (v2)
│   TotalNoFlavor for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TotalNoTime_AK8PFPuppi (v2)
│   TotalNoTime for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TotalNoFlavorNoTime_AK8PFPuppi (v2)
│   TotalNoFlavorNoTime for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorZJet_AK8PFPuppi (v2)
│   FlavorZJet for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorPhotonJet_AK8PFPuppi (v2)
│   FlavorPhotonJet for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorPureGluon_AK8PFPuppi (v2)
│   FlavorPureGluon for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorPureQuark_AK8PFPuppi (v2)
│   FlavorPureQuark for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorPureCharm_AK8PFPuppi (v2)
│   FlavorPureCharm for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_FlavorPureBottom_AK8PFPuppi (v2)
│   FlavorPureBottom for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TimeRunA_AK8PFPuppi (v2)
│   TimeRunA for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TimeRunB_AK8PFPuppi (v2)
│   TimeRunB for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TimeRunC_AK8PFPuppi (v2)
│   TimeRunC for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_TimeRunD_AK8PFPuppi (v2)
│   TimeRunD for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_CorrelationGroupMPFInSitu_AK8PFPuppi (v2)
│   CorrelationGroupMPFInSitu for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_CorrelationGroupIntercalibration_AK8PFPuppi (v2)
│   CorrelationGroupIntercalibration for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_CorrelationGroupbJES_AK8PFPuppi (v2)
│   CorrelationGroupbJES for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_CorrelationGroupFlavor_AK8PFPuppi (v2)
│   CorrelationGroupFlavor for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_CorrelationGroupUncorrelated_AK8PFPuppi (v2)
│   CorrelationGroupUncorrelated for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_FlavorQCD_AK8PFPuppi (v2)
│   Regrouped_FlavorQCD for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_RelativeBal_AK8PFPuppi (v2)
│   Regrouped_RelativeBal for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_HF_AK8PFPuppi (v2)
│   Regrouped_HF for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_BBEC1_AK8PFPuppi (v2)
│   Regrouped_BBEC1 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_EC2_AK8PFPuppi (v2)
│   Regrouped_EC2 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_Absolute_AK8PFPuppi (v2)
│   Regrouped_Absolute for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_Absolute_2018_AK8PFPuppi (v2)
│   Regrouped_Absolute_2018 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_HF_2018_AK8PFPuppi (v2)
│   Regrouped_HF_2018 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_EC2_2018_AK8PFPuppi (v2)
│   Regrouped_EC2_2018 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_RelativeSample_2018_AK8PFPuppi (v2)
│   Regrouped_RelativeSample_2018 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_BBEC1_2018_AK8PFPuppi (v2)
│   Regrouped_BBEC1_2018 for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_V5_MC_Regrouped_Total_AK8PFPuppi (v2)
│   Regrouped_Total for AK8PFPuppi jets, created from Summer19UL18_V5_MC by using 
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
├── 📈 Summer19UL18_JRV2_MC_PtResolution_AK8PFPuppi (v2)
│   PtResolution for AK8PFPuppi jets, created from Summer19UL18_JRV2_MC by using 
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
├── 📈 Summer19UL18_JRV2_MC_ScaleFactor_AK8PFPuppi (v2)
│   ScaleFactor for AK8PFPuppi jets, created from Summer19UL18_JRV2_MC by using 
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
├── 📈📈 Summer19UL18_RunA_V5_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from Summer19UL18_RunA_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭──────────────────── 🔢 stack ─────────────────────╮
│   │ Summer19UL18_RunA_V5_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL18_RunA_V5_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL18_RunA_V5_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL18_RunA_V5_DATA_L2L3Residual_AK8PFPuppi │
│   ╰───────────────────────────────────────────────────╯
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
├── 📈📈 Summer19UL18_RunB_V5_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from Summer19UL18_RunB_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭──────────────────── 🔢 stack ─────────────────────╮
│   │ Summer19UL18_RunB_V5_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL18_RunB_V5_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL18_RunB_V5_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL18_RunB_V5_DATA_L2L3Residual_AK8PFPuppi │
│   ╰───────────────────────────────────────────────────╯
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
├── 📈📈 Summer19UL18_RunC_V5_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from Summer19UL18_RunC_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭──────────────────── 🔢 stack ─────────────────────╮
│   │ Summer19UL18_RunC_V5_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL18_RunC_V5_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL18_RunC_V5_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL18_RunC_V5_DATA_L2L3Residual_AK8PFPuppi │
│   ╰───────────────────────────────────────────────────╯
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
├── 📈📈 Summer19UL18_RunD_V5_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction for AK8PFPuppi created from Summer19UL18_RunD_V5_DATA by using 
│   https://gitlab.cern.ch/cms-jetmet/jerc2json
│   ╭──────────────────── 🔢 stack ─────────────────────╮
│   │ Summer19UL18_RunD_V5_DATA_L1FastJet_AK8PFPuppi    │
│   │ Summer19UL18_RunD_V5_DATA_L2Relative_AK8PFPuppi   │
│   │ Summer19UL18_RunD_V5_DATA_L3Absolute_AK8PFPuppi   │
│   │ Summer19UL18_RunD_V5_DATA_L2L3Residual_AK8PFPuppi │
│   ╰───────────────────────────────────────────────────╯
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
└── 📈📈 Summer19UL18_V5_MC_L1L2L3Res_AK8PFPuppi
    compound correction for AK8PFPuppi created from Summer19UL18_V5_MC by using 
    https://gitlab.cern.ch/cms-jetmet/jerc2json
    ╭───────────────── 🔢 stack ─────────────────╮
    │ Summer19UL18_V5_MC_L1FastJet_AK8PFPuppi    │
    │ Summer19UL18_V5_MC_L2Relative_AK8PFPuppi   │
    │ Summer19UL18_V5_MC_L3Absolute_AK8PFPuppi   │
    │ Summer19UL18_V5_MC_L2L3Residual_AK8PFPuppi │
    ╰────────────────────────────────────────────╯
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
