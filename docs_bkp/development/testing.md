# Testing

Testing the `correctionlib` scripts locally.

```shell
./tests/comparefiles.py ../JME/Run2-2018-UL-NanoAODv9/jet_jerc.json.gz ../JME/Run2-2018-UL-NanoAODv9/jet_jerc_old.json.gz
./tests/generate_html.py -i ../JME/Run2-2018-UL-NanoAODv9 -o ../docs/docs/corrections/JME/Run2-2018-UL-NanoAODv9/20250505 -p cms-analysis-metadata/JME/Run2-2018-UL-NanoAODv9
./tests/generate_html.py -i ../JME/Run2-2018-UL-NanoAODv9 -o ../docs/docs/corrections_era/Run2-2018-UL-NanoAODv9/JME/20250505 -p cms-analysis-metadata/JME/Run2-2018-UL-NanoAODv9
./tests/generate_html.py -i ../JME/Run2-2018-UL-NanoAODv9 -o ../docs/docs/corrections/JME/Run2-2018-UL-NanoAODv9/main -p cms-analysis-metadata/JME/Run2-2018-UL-NanoAODv9
./tests/generate_html.py -i ../JME/Run2-2018-UL-NanoAODv9 -o ../docs/docs/corrections_era/Run2-2018-UL-NanoAODv9/JME/main -p cms-analysis-metadata/JME/Run2-2018-UL-NanoAODv9
```
