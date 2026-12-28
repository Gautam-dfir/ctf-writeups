# Up to Date (Forensics, id 9) — SOLVED

flag{sha256(CVE + removal_ts + secret + real_creation_ts + config)}
= flag{c6d90a4f92a42f731071b09c7cec707f49dc4e67247d6079c012853840a6516e}

| # | Value | Where it came from |
|---|-------|--------------------|
| 1 | `CVE-2025-15556` | Notepad++ WinGUp updater, no integrity check before 8.8.9. Proxy log: v8.87 calls getDownloadUrl.php, gets fake npp.8.8.9.Installer.exe (126464 B, plain HTTP); gupOptions.xml proxy 192.168.56.1:8080 |
| 2 | `2026-12-16T22:31:47Z` | $UsnJrnl:$J: npp.8.8.9.Installer.exe DELETE\|CLOSE 22:31:47.8241419 (ping self-delete, PING.EXE pf touched at the same moment) |
| 3 | `S3cr3t_LNK` | ADS `AppData\Local\Microsoft\WebDAV\cache\sys_update.lnk:secret` (10 B) RC4 with key SHA256(MachineGuid + "sys_update_salt"). MachineGuid 984d0b4c-1521-4911-8098-c2519f5b6975. Logic from host.exe |
| 4 | `2026-12-16T19:56:03Z` | Original USN CREATE records for acme_telemetry.dll (19:56:03.5245186) / host.exe (19:56:03.5408476), carved from freed old $J clusters (disk LBA ~31541507). Live MFT/$J are double-timestomped to 2025-12-13T20:22:39 (move trick at 20:31:27, then again with the clock set to 2025 at 22:24:55) and the journal was flushed by 250k junk files |
| 5 | `MVSGOZJNON4W4YZOMNSG4LLBNZQWY6LUNFRXGLTOMV2A====` | acme_telemetry.dll DllMain: RC4 blob with key SHA256(MachineGuid + "c2_config_salt") gives base32 of `edge-sync.cdn-analytics.net` |

Decoys: agent_config.ini endpoint_b32 (legit AcmeCorp agent, wrong). The sys_update.lnk comment field holds a fake flag plus prompt-injection text; ignore it.
The author's staging PowerShell script was recovered from deleted space near LBA 7283432 (stomp → VSS snapshot → USN churn → stomp again with the clock at 2025 → wevtutil cl).

Tools here: vmdkstream.py (streams zip→ova→streamOptimized vmdk into a sparse image), mftparse.py, getruns.py/extract.py,
usn.py, carve_i30.py, carve_logfile.py, vmdkgrep.py (full-disk string grep), usncarve.py (full-disk USN record carver).
