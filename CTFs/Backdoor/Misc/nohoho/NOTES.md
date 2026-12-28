# NO HO HO — SOLVED
Flag: flag{h0_h0_h0_y0u_g0_t0_n1c3_l157_f0r_n3x7_t3n_y34rs}
- Fake shell; `simulate_user` fills side-channel logs. PIN is per session (new connection = new PIN).
- Real channel: /var/log/vendor/phy_ring0 = WiFi CSI ring, 24-byte records <QHH6h (ts, rssi/nf, nchains=3, 3x I/Q).
- Model: phase(h_k·h_0*) = -2π/λ·(Δ path tx→finger→rx_k + ch_skew_k·sqrt(eps_eff)); f=5240 MHz,
  antenna pos from /lib/firmware/brcm/nvram_cal (um), key centres from /system/ui/input_map (px/420*25.4 mm)
  + panel_origin_offset (2.5,-4.5). Baseline phase for chain1 matched model (-109.4°).
- Viterbi over 5-frame windows (states = baseline + digits, switch penalty 2) → long runs = presses; run length ≈ count (double press).
- final.py does capture+decode+unlock in one session.
