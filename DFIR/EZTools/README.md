# Eric Zimmerman Tools — Kali setup

Source: https://ericzimmerman.github.io/ (.NET 10 builds, `/net/` URLs)

## Layout
- `bin/`   wrappers (on PATH via ~/.zshrc)
- `cli/`   RECmd, SBECmd, MFTECmd, EvtxECmd, PECmd, AmcacheParser, LECmd -> native Linux via ~/.dotnet (.NET 10 runtime)
- `gui/`   RegistryExplorer, ShellBagsExplorer, TimelineExplorer (Windows WPF apps)
- `wineprefix/` isolated Wine prefix with Windows .NET 10 + Desktop runtime
- `zips/`  original downloads (copy GUI zips to a Windows VM; extract with 7-Zip there)

## Status on Kali
| Tool              | Linux        |
|-------------------|--------------|
| RECmd             | native ✅    |
| SBECmd            | native ✅    |
| MFTECmd           | native ✅    |
| EvtxECmd          | native ✅ (474 maps) |
| PECmd             | native ✅ (Win10 MAM prefetch OK) |
| AmcacheParser     | native ✅    |
| LECmd             | native ✅    |
| TimelineExplorer  | Wine ✅      |
| RegistryExplorer  | Wine ❌ (crashes: "method not implemented") -> Windows VM |
| ShellBagsExplorer | Wine ❌ -> Windows VM |

## Quick usage (KAPE triage at ./C)
    RECmd  -d C/Users --bn ~/DFIR/EZTools/cli/RECmd/BatchExamples/Kroll_Batch.reb --csv out/reg
    RECmd  -d C/Windows/System32/config --bn ~/DFIR/EZTools/cli/RECmd/BatchExamples/Kroll_Batch.reb --csv out/reg
    SBECmd -d C/Users --csv out/shellbags
    MFTECmd -f 'C/$MFT' --csv out/mft --csvf mft.csv
    MFTECmd -f 'C/$Extend/$J' -m 'C/$MFT' --csv out/mft --csvf usnj.csv
    EvtxECmd -d C/Windows/System32/winevt/Logs --csv out/evtx --csvf evtx.csv
    PECmd  -d C/Windows/prefetch --csv out/prefetch -q
    AmcacheParser -f C/Windows/AppCompat/Programs/Amcache.hve -i --csv out/amcache
    LECmd  -d C/Users --csv out/lnk -q
    TimelineExplorer      # open the CSVs above

## Update
    # re-download the /net/*.zip files and re-extract; runtime:
    bash dotnet-install.sh --channel 10.0 --runtime dotnet --install-dir ~/.dotnet

## Event log maps
    EvtxECmd --sync    # refresh Maps/ from GitHub before a new challenge
