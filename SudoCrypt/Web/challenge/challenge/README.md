# GHOST IN THE RED CITY

**Category:** reversing
**Flag format:** `sUd0CrYpT{...}`

---

```
    +--------------------------------------------------+
    |            S U D - 8   ENTERTAINMENT             |
    |          Sudo Cryptic Systems  (c) 1987          |
    |               firmware rev 1.03                  |
    +--------------------------------------------------+
```

We pulled a SUD-8 out of a shuttered arcade. The console still powers on. The
cartridge still spins up. The security chip disagrees.

The cabinet inside the game has been running since 1987 and would like you to
know that it is not angry.

```
./arcade ghost.cart
```

---

## Files

| file         | what it is                                    |
|--------------|-----------------------------------------------|
| `arcade`     | the SUD-8 host emulator (x86-64 ELF)          |
| `ghost.cart` | the cartridge                                 |
| `DATASHEET.md` | the SUD-8 programmer's reference             |

The datasheet is not a hint, it is a courtesy. Reversing an emulator you were
handed the manual for is not the interesting part of this challenge.

## Requirements

SDL2. On Debian/Ubuntu:

```
sudo apt install libsdl2-2.0-0
```

## Controls

```
arrows / WASD   move
Z or SPACE      jump
X               attack
C or LSHIFT     dash
ENTER           start
ESC             quit
```

## Command line

```
./arcade <cart> [options]

  --key HEX        supply the security chip key without being prompted
  --replay FILE    read one input byte per frame from FILE instead of the
                   keyboard
  --record FILE    write one input byte per frame to FILE
  --input FILE     answer in-game text prompts from FILE, one line each
  --headless       run with no window
  --frames N       stop after N frames
  --shot F.bmp     write a screenshot
  --shot-frame N   take that screenshot on frame N
  --scale N        window scale factor (default 3)
  --wav OUT.wav    record the PSG output to a wav file
```

Input bitmask, one byte per frame:

```
  1 LEFT   2 RIGHT   4 UP   8 DOWN   16 JUMP   32 ATTACK   64 DASH   128 START
```

Audio is generated in lockstep with video, so `--wav` output is deterministic
too.

The console is deterministic. The same replay file always produces the same
run, which is the intended way to solve the middle of this challenge. You are
not expected to have inhuman reflexes. You are expected to know exactly which
buttons to press and when.

## Notes

There are three locks between you and the flag. They are chained: you cannot
skip one by patching it out, because each one produces the key material the
next one needs.

The flag is never a contiguous string in memory at any point.

Nothing in this challenge requires guessing. Everything you need is in the
binary, the cartridge, or on screen.

Good luck.

---

*Sudo Cryptic Systems accepts no liability for cabinets that have become
self-aware during the warranty period.*
