[[Home]] · [[Data rules]] · [[Glossary]]

## Ten-minute offline tour

Install Git and **Python 3.11 or newer**. Run one block from a folder where you want to clone the project. If already cloned, start inside the repository and skip the clone and cd lines. No API keys, additional packages or database are needed. After cloning, the commands run offline.

### macOS or Linux

```sh
git clone https://github.com/shawnkhattak/asia-lng.git
cd asia-lng
export PYTHONPATH=src
python3 -m asia_lng sources
python3 -m asia_lng demo --as-of 2026-02-01
python3 -m asia_lng demo --as-of 2026-03-01
python3 -m unittest discover -s tests -v
python3 scripts/check.py
```

### Windows PowerShell

```powershell
git clone https://github.com/shawnkhattak/asia-lng.git
Set-Location asia-lng
$env:PYTHONPATH = "src"
py -3 -m asia_lng sources
py -3 -m asia_lng demo --as-of 2026-02-01
py -3 -m asia_lng demo --as-of 2026-03-01
py -3 -m unittest discover -s tests -v
py -3 scripts/check.py
```

## Check the result

The catalog currently lists four candidates, **jp_customs_import**, **jp_anre_stock**, **jp_jera_news** and **jp_jma_daily**. Add `--market JP` to the sources command to filter by reporter. A missing market returns no registered sources.

```text
Synthetic data | December 2025 | as of 2026-02-01T00:00:00Z
400 tonnes | 30,000,000 JPY | 75,000.00 JPY/t
Synthetic data | December 2025 | as of 2026-03-01T00:00:00Z
300 tonnes | 24,000,000 JPY | 80,000.00 JPY/t
```

The second release removed a cheaper supplier. Total tonnes fell while the average unit value rose. See [[Data rules]] for the calculation. Expect seven passing tests and an OK line. The consistency check counts 25 original pilot issues and four source cards. It does not count all GitHub issues.

| Folder | What to open |
| --- | --- |
| src/asia_lng/ | Command entry point, shared market calculations and Japan example reader |
| catalog/ | Candidate source files |
| examples/ | Synthetic trade releases |
| tests/ | Revision, scope and data quality tests |
| scripts/ | Documentation and catalog checks |
| docs/ | Architecture, operations and delivery specifications |
| research/ | Study designs and the intake template |
| wiki/ | Versioned copies of the guides |

## If something fails

| Symptom | Fix |
| --- | --- |
| No module named asia_lng | Check that you can see src and tests in the current folder. Set PYTHONPATH again in this shell. |
| Python command missing | Check python3 --version or py -3 --version. On Windows use python instead of py -3 if it points to Python 3.11+. |
| No approved version | A cutoff before January 25, 2026 at 09:00 UTC predates the first example. The command uses midnight UTC. |
| No live numbers | Expected. The example reads a local file. The candidate sources are disabled. |
