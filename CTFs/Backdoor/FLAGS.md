# BackdoorCTF 2026 — Flags & Status

Target: https://backdoor.infoseciitr.in  (CTFd, team mode)
Window: Sat 19 Dec 2026 17:30 IST → Sun 20 Dec 2026 17:30 IST (24h)
Auth: API token (ctfd MCP)
Policy: SUBMIT flags as found. Scope: Web + Crypto; user expanded (19 Dec 19:40): all challenges with 30-40+ solves first.

## SOLVED (flags recovered)

| # | Challenge | Category | Solves | Flag |
|---|-----------|----------|-------:|------|
| 18 | Chainvote | Crypto | 88 | `flag{wh0_n33ds_st4k3_wh3n_y0u_c4n_f0rg3_th3_ch41n_v0t3}` (submitted) |
| 19 | Non-Aligned Resonance | Crypto | 22 | solved by teammate |
| 15 | Silicon Wrapped | Crypto | 35 | `flag{wy4_bruh_57ill_bu1lding_7h4t_57airc4s3}` (submitted) |
| 8 | Formforge | Web | 63 | `flag{f0rmf0rge_s3l3ct3dc0nt3nt_mXSS}` (submitted) |
| 9 | Up to Date | Forensics | 115 | `flag{c6d90a4f92a42f731071b09c7cec707f49dc4e67247d6079c012853840a6516e}` (submitted) |
| 6 | NO HO HO | Misc | 63 | `flag{h0_h0_h0_y0u_g0_t0_n1c3_l157_f0r_n3x7_t3n_y34rs}` (submitted) |

## IN PROGRESS / BLOCKED / NEEDS MORE TIME

| # | Challenge | Category | Solves | Status |
|---|-----------|----------|-------:|--------|
| 20 | WrapVault | Web | 40 | stuck: privileged recap APIs 403 for all accounts; see Web/wrapvault/NOTES.md |
| 3 | Gift Wrapper | Web | 17 | foothold mapped (cache-key ignores query → poison /studio?team=T; noscript breakout XSS); XS-leak oracle on vault not found yet |
