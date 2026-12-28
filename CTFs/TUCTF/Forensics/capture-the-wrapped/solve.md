# Capture the Wrapped (Forensics, 161 solves)  —  TUCTF{XJLAPTVNBKLEYLU}

Target: https://capture-the-wrapped.tuctf.com  (Spotify-Wrapped clone "Wavvy")

- HTML comment has a DECOY: TUCTF{n1c3_try_but_th1s_1s_n0t_1t}
- app.js loads 5 tracks at audio/t1.mp3 .. audio/t5.mp3
- Real flag is hidden in the SPECTROGRAM of t3.mp3 (~44-57s, ~21 kHz band):
    sox t3.mp3 crop.wav trim 44 16
    sox crop.wav -n remix 1 spectrogram -x 1900 -y 500 -z 95 -o zoom.png
  Reads: TUCTF{XJLAPTVNBKLEYLU}
