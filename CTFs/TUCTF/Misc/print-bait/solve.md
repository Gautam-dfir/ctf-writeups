# Print Bait Ooh Ha Ha! (Misc, 159 solves)  —  TUCTF{r3DW1r3_r360117H_Pr1N7}

Service: nc chal.tuctf.com 30003  — emulates a Marlin 2.1.2 3D printer (G-code).
M20 lists SD files; M23 <file> then M24 "prints" (streams) a file's G-code.
Parse G0/G1 X/Y extruding moves and plot the toolpath -> it DRAWS text.

"Print Bait": Wrench/3dbenchy/rocky are real models (decoys). The flag is split
across the three "secret project" prints (read each file's layer-0 toolpath):
  HSG_ENCL_v3_FINAL.GCO   -> "tuctf{"        (opener / confirmation)
  PROJ_ELROND_v3.GCO      -> "r3DW1r3_r360117" (gap rendered as underscore)
  PROJ_HAILMARY_REV_15c   -> "H_Pr1N7}"      (closer; "PRINT")

Concatenated: TUCTF{r3DW1r3_r360117H_Pr1N7}   (verified correct on submit)
