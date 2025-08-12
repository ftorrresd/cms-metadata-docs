# Run2-2016preVFP-UL-NanoAODv9

- Version: 20220201
- Repository: [cms-analysis-metadata/JME/Run2-2016preVFP-UL-NanoAODv9@20220201](https://gitlab.cern.ch/cms-analysis-metadata/JME/Run2-2016preVFP-UL-NanoAODv9/-/tree/20220201)
- CVMFS path: `/cvmfs/cms-griddata.cern.ch/cat/metadata/JME/Run2-2016preVFP-UL-NanoAODv9/20220201`

## fatJet_jerc

```text
CorrectionSet (schema v2)
Merged from Summer20UL16APV_JRV3_MC_AK8PFPuppi.json.gz 
Summer19UL16APV_RunBCD_V7_DATA_AK8PFPuppi.json.gz 
Summer19UL16APV_RunEF_V7_DATA_AK8PFPuppi.json.gz 
Summer19UL16APV_V7_MC_AK8PFPuppi.json.gz
📂
├── 📈 Summer20UL16APV_JRV3_MC_PtResolution_AK8PFPuppi (v1)
│   PtResolution for AK8PFPuppi created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_EtaResolution_AK8PFPuppi (v1)
│   EtaResolution for AK8PFPuppi created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_PhiResolution_AK8PFPuppi (v1)
│   PhiResolution for AK8PFPuppi created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_ScaleFactor_AK8PFPuppi (v1)
│   ScaleFactor for AK8PFPuppi created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK8PFPuppi (v1)
│   L1FastJet for AK8PFPuppi created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK8PFPuppi (v1)
│   L2Relative for AK8PFPuppi created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK8PFPuppi (v1)
│   L3Absolute for AK8PFPuppi created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK8PFPuppi (v1)
│   L2L3Residual for AK8PFPuppi created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK8PFPuppi (v1)
│   L1FastJet for AK8PFPuppi created from Summer19UL16APV_RunEF_V7_DATA by using
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK8PFPuppi (v1)
│   L2Relative for AK8PFPuppi created from Summer19UL16APV_RunEF_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK8PFPuppi (v1)
│   L3Absolute for AK8PFPuppi created from Summer19UL16APV_RunEF_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK8PFPuppi (v1)
│   L2L3Residual for AK8PFPuppi created from Summer19UL16APV_RunEF_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L1FastJet_AK8PFPuppi (v1)
│   L1FastJet for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_V7_MC_L2Relative_AK8PFPuppi (v1)
│   L2Relative for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L3Absolute_AK8PFPuppi (v1)
│   L3Absolute for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2L3Residual_AK8PFPuppi (v1)
│   L2L3Residual for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteStat_AK8PFPuppi (v1)
│   AbsoluteStat for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteScale_AK8PFPuppi (v1)
│   AbsoluteScale for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteFlavMap_AK8PFPuppi (v1)
│   AbsoluteFlavMap for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteMPFBias_AK8PFPuppi (v1)
│   AbsoluteMPFBias for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Fragmentation_AK8PFPuppi (v1)
│   Fragmentation for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionECAL_AK8PFPuppi (v1)
│   SinglePionECAL for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionHCAL_AK8PFPuppi (v1)
│   SinglePionHCAL for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorQCD_AK8PFPuppi (v1)
│   FlavorQCD for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimePtEta_AK8PFPuppi (v1)
│   TimePtEta for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC1_AK8PFPuppi (v1)
│   RelativeJEREC1 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC2_AK8PFPuppi (v1)
│   RelativeJEREC2 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJERHF_AK8PFPuppi (v1)
│   RelativeJERHF for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtBB_AK8PFPuppi (v1)
│   RelativePtBB for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC1_AK8PFPuppi (v1)
│   RelativePtEC1 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC2_AK8PFPuppi (v1)
│   RelativePtEC2 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtHF_AK8PFPuppi (v1)
│   RelativePtHF for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeBal_AK8PFPuppi (v1)
│   RelativeBal for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeSample_AK8PFPuppi (v1)
│   RelativeSample for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeFSR_AK8PFPuppi (v1)
│   RelativeFSR for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatFSR_AK8PFPuppi (v1)
│   RelativeStatFSR for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatEC_AK8PFPuppi (v1)
│   RelativeStatEC for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatHF_AK8PFPuppi (v1)
│   RelativeStatHF for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpDataMC_AK8PFPuppi (v1)
│   PileUpDataMC for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtRef_AK8PFPuppi (v1)
│   PileUpPtRef for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtBB_AK8PFPuppi (v1)
│   PileUpPtBB for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC1_AK8PFPuppi (v1)
│   PileUpPtEC1 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC2_AK8PFPuppi (v1)
│   PileUpPtEC2 for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtHF_AK8PFPuppi (v1)
│   PileUpPtHF for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpMuZero_AK8PFPuppi (v1)
│   PileUpMuZero for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpEnvelope_AK8PFPuppi (v1)
│   PileUpEnvelope for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPileUp_AK8PFPuppi (v1)
│   SubTotalPileUp for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalRelative_AK8PFPuppi (v1)
│   SubTotalRelative for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPt_AK8PFPuppi (v1)
│   SubTotalPt for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalScale_AK8PFPuppi (v1)
│   SubTotalScale for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalAbsolute_AK8PFPuppi (v1)
│   SubTotalAbsolute for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalMC_AK8PFPuppi (v1)
│   SubTotalMC for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Total_AK8PFPuppi (v1)
│   Total for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavor_AK8PFPuppi (v1)
│   TotalNoFlavor for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoTime_AK8PFPuppi (v1)
│   TotalNoTime for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavorNoTime_AK8PFPuppi (v1)
│   TotalNoFlavorNoTime for AK8PFPuppi created from Summer19UL16APV_V7_MC by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorZJet_AK8PFPuppi (v1)
│   FlavorZJet for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPhotonJet_AK8PFPuppi (v1)
│   FlavorPhotonJet for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureGluon_AK8PFPuppi (v1)
│   FlavorPureGluon for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureQuark_AK8PFPuppi (v1)
│   FlavorPureQuark for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureCharm_AK8PFPuppi (v1)
│   FlavorPureCharm for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureBottom_AK8PFPuppi (v1)
│   FlavorPureBottom for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunBCD_AK8PFPuppi (v1)
│   TimeRunBCD for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunEF_AK8PFPuppi (v1)
│   TimeRunEF for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunGH_AK8PFPuppi (v1)
│   TimeRunGH for AK8PFPuppi created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupMPFInSitu_AK8PFPuppi (v1)
│   CorrelationGroupMPFInSitu for AK8PFPuppi created from Summer19UL16APV_V7_MC 
│   by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupIntercalibration_AK8PFPuppi (v1)
│   CorrelationGroupIntercalibration for AK8PFPuppi created from 
│   Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupbJES_AK8PFPuppi (v1)
│   CorrelationGroupbJES for AK8PFPuppi created from Summer19UL16APV_V7_MC by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupFlavor_AK8PFPuppi (v1)
│   CorrelationGroupFlavor for AK8PFPuppi created from Summer19UL16APV_V7_MC by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupUncorrelated_AK8PFPuppi (v1)
│   CorrelationGroupUncorrelated for AK8PFPuppi created from 
│   Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈📈 Summer19UL16APV_RunBCD_V7_DATA_L1L2L3Res_AK8PFPuppi
│   compound correction created from Summer19UL16APV_RunBCD_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
│   compound correction created from Summer19UL16APV_RunEF_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
    compound correction created from Summer19UL16APV_V7_MC by using 
    https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
    SONs.py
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
    │ pT of the jet before specific correction (for JER: after all corrections │
    │ applied)                                                                 │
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
Merged from Summer20UL16APV_JRV3_MC_AK4PFchs.json.gz 
Summer19UL16APV_RunBCD_V7_DATA_AK4PFchs.json.gz 
Summer19UL16APV_RunEF_V7_DATA_AK4PFchs.json.gz 
Summer19UL16APV_V7_MC_AK4PFchs.json.gz
📂
├── 📈 Summer20UL16APV_JRV3_MC_PtResolution_AK4PFchs (v1)
│   PtResolution for AK4PFchs created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_EtaResolution_AK4PFchs (v1)
│   EtaResolution for AK4PFchs created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_PhiResolution_AK4PFchs (v1)
│   PhiResolution for AK4PFchs created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 27, Formula: 183
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-4.7, 4.7), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer20UL16APV_JRV3_MC_ScaleFactor_AK4PFchs (v1)
│   ScaleFactor for AK4PFchs created from Summer20UL16APV_JRV3_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L1FastJet_AK4PFchs (v1)
│   L1FastJet for AK4PFchs created from Summer19UL16APV_RunBCD_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2Relative_AK4PFchs (v1)
│   L2Relative for AK4PFchs created from Summer19UL16APV_RunBCD_V7_DATA by using
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L3Absolute_AK4PFchs (v1)
│   L3Absolute for AK4PFchs created from Summer19UL16APV_RunBCD_V7_DATA by using
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunBCD_V7_DATA_L2L3Residual_AK4PFchs (v1)
│   L2L3Residual for AK4PFchs created from Summer19UL16APV_RunBCD_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L1FastJet_AK4PFchs (v1)
│   L1FastJet for AK4PFchs created from Summer19UL16APV_RunEF_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2Relative_AK4PFchs (v1)
│   L2Relative for AK4PFchs created from Summer19UL16APV_RunEF_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L3Absolute_AK4PFchs (v1)
│   L3Absolute for AK4PFchs created from Summer19UL16APV_RunEF_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_RunEF_V7_DATA_L2L3Residual_AK4PFchs (v1)
│   L2L3Residual for AK4PFchs created from Summer19UL16APV_RunEF_V7_DATA by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 37
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L1FastJet_AK4PFchs (v1)
│   L1FastJet for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
├── 📈 Summer19UL16APV_V7_MC_L2Relative_AK4PFchs (v1)
│   L2Relative for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 83
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L3Absolute_AK4PFchs (v1)
│   L3Absolute for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_L2L3Residual_AK4PFchs (v1)
│   L2L3Residual for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 1, Formula: 2
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.191, 5.191), overflow ok                                      │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteStat_AK4PFchs (v1)
│   AbsoluteStat for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteScale_AK4PFchs (v1)
│   AbsoluteScale for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteFlavMap_AK4PFchs (v1)
│   AbsoluteFlavMap for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_AbsoluteMPFBias_AK4PFchs (v1)
│   AbsoluteMPFBias for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Fragmentation_AK4PFchs (v1)
│   Fragmentation for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionECAL_AK4PFchs (v1)
│   SinglePionECAL for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SinglePionHCAL_AK4PFchs (v1)
│   SinglePionHCAL for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorQCD_AK4PFchs (v1)
│   FlavorQCD for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimePtEta_AK4PFchs (v1)
│   TimePtEta for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC1_AK4PFchs (v1)
│   RelativeJEREC1 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJEREC2_AK4PFchs (v1)
│   RelativeJEREC2 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeJERHF_AK4PFchs (v1)
│   RelativeJERHF for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtBB_AK4PFchs (v1)
│   RelativePtBB for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC1_AK4PFchs (v1)
│   RelativePtEC1 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtEC2_AK4PFchs (v1)
│   RelativePtEC2 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativePtHF_AK4PFchs (v1)
│   RelativePtHF for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeBal_AK4PFchs (v1)
│   RelativeBal for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeSample_AK4PFchs (v1)
│   RelativeSample for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeFSR_AK4PFchs (v1)
│   RelativeFSR for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatFSR_AK4PFchs (v1)
│   RelativeStatFSR for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatEC_AK4PFchs (v1)
│   RelativeStatEC for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_RelativeStatHF_AK4PFchs (v1)
│   RelativeStatHF for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpDataMC_AK4PFchs (v1)
│   PileUpDataMC for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtRef_AK4PFchs (v1)
│   PileUpPtRef for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtBB_AK4PFchs (v1)
│   PileUpPtBB for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC1_AK4PFchs (v1)
│   PileUpPtEC1 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtEC2_AK4PFchs (v1)
│   PileUpPtEC2 for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpPtHF_AK4PFchs (v1)
│   PileUpPtHF for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpMuZero_AK4PFchs (v1)
│   PileUpMuZero for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_PileUpEnvelope_AK4PFchs (v1)
│   PileUpEnvelope for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPileUp_AK4PFchs (v1)
│   SubTotalPileUp for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalRelative_AK4PFchs (v1)
│   SubTotalRelative for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalPt_AK4PFchs (v1)
│   SubTotalPt for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalScale_AK4PFchs (v1)
│   SubTotalScale for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalAbsolute_AK4PFchs (v1)
│   SubTotalAbsolute for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_SubTotalMC_AK4PFchs (v1)
│   SubTotalMC for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_Total_AK4PFchs (v1)
│   Total for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavor_AK4PFchs (v1)
│   TotalNoFlavor for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoTime_AK4PFchs (v1)
│   TotalNoTime for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TotalNoFlavorNoTime_AK4PFchs (v1)
│   TotalNoFlavorNoTime for AK4PFchs created from Summer19UL16APV_V7_MC by using
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorZJet_AK4PFchs (v1)
│   FlavorZJet for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPhotonJet_AK4PFchs (v1)
│   FlavorPhotonJet for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureGluon_AK4PFchs (v1)
│   FlavorPureGluon for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureQuark_AK4PFchs (v1)
│   FlavorPureQuark for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureCharm_AK4PFchs (v1)
│   FlavorPureCharm for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_FlavorPureBottom_AK4PFchs (v1)
│   FlavorPureBottom for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunBCD_AK4PFchs (v1)
│   TimeRunBCD for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunEF_AK4PFchs (v1)
│   TimeRunEF for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_TimeRunGH_AK4PFchs (v1)
│   TimeRunGH for AK4PFchs created from Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupMPFInSitu_AK4PFchs (v1)
│   CorrelationGroupMPFInSitu for AK4PFchs created from Summer19UL16APV_V7_MC by
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupIntercalibration_AK4PFchs (v1)
│   CorrelationGroupIntercalibration for AK4PFchs created from 
│   Summer19UL16APV_V7_MC by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupbJES_AK4PFchs (v1)
│   CorrelationGroupbJES for AK4PFchs created from Summer19UL16APV_V7_MC by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupFlavor_AK4PFchs (v1)
│   CorrelationGroupFlavor for AK4PFchs created from Summer19UL16APV_V7_MC by 
│   using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈 Summer19UL16APV_V7_MC_CorrelationGroupUncorrelated_AK4PFchs (v1)
│   CorrelationGroupUncorrelated for AK4PFchs created from Summer19UL16APV_V7_MC
│   by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
│   Node counts: Binning: 41, FormulaRef: 1960, Formula: 1
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetPt (real)                                                             │
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
│   │ Range: [-inf, inf), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──────────────────────────────── ▶ input ─────────────────────────────────╮
│   │ JetEta (real)                                                            │
│   │ pseudorapidity of the jet                                                │
│   │ Range: [-5.4, 5.4), overflow ok                                          │
│   ╰──────────────────────────────────────────────────────────────────────────╯
│   ╭──── ◀ output ─────╮
│   │ correction (real) │
│   │ No description    │
│   ╰───────────────────╯
├── 📈📈 Summer19UL16APV_RunBCD_V7_DATA_L1L2L3Res_AK4PFchs
│   compound correction created from Summer19UL16APV_RunBCD_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
│   compound correction created from Summer19UL16APV_RunEF_V7_DATA by using 
│   https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
│   SONs.py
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
│   │ pT of the jet before specific correction (for JER: after all corrections │
│   │ applied)                                                                 │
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
    compound correction created from Summer19UL16APV_V7_MC by using 
    https://github.com/cms-jet/JECDatabase/tree/master/scripts/JERC2JSON/createJ
    SONs.py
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
    │ pT of the jet before specific correction (for JER: after all corrections │
    │ applied)                                                                 │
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
