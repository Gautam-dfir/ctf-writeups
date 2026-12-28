# Practice writeup – t15_rust

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=c9eb71deaae99ddf2c59f5adb30dce5356633285, with debug_info, not stripped`.

Language indicators: rust, c++. Stripped: False.

Strings that stood out:

- `_Unwind_Resume` at offset 0xbeb
- `_Unwind_GetIP` at offset 0xc5e
- `_Unwind_GetTextRelBase` at offset 0xc90
- `_Unwind_GetDataRelBase` at offset 0xca7
- `_Unwind_Backtrace` at offset 0xd25
- `pthread_key_create` at offset 0xdd5
- `pthread_key_delete` at offset 0xde8
- `_Unwind_GetLanguageSpecificData` at offset 0xe59

## Locating the check

- `t15_rust::main` @ 0x14cc0: references success message; references failure message; 17 byte-vs-constant compares (char-by-char check); bit shifts/rotations
- `_RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with_globalNCNvB6_7resolves_0EBc_` @ 0x18ad4: references failure message; references flag-like string; calls compare function(s): bcmp; 18 byte-vs-constant compares (char-by-char check)
- `_RNvMs_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB4_7Context3new` @ 0x33eb1: references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check); 3 xor operations

## Reconstructing the logic

- char-by-char comparison: `flag{rust_4dd_13}` 

## Result

- `flag{rust_4dd_13}` – char-by-char compare reconstruction (capstone) (identity), confidence medium, unverified
- `vne_erusolc{::desac_neht_elbarongi_esac::esacrewol_ot::}` – reverse decode (reverse), confidence low, unverified
- `vne_erusolc{::ridhcdda_nwaps_xisop_teg::nwaps_xisop::}` – reverse decode (reverse), confidence low, unverified
- `vne_erusolc{::dekcehcnu_txen_gnitacollaed::}` – reverse decode (reverse), confidence low, unverified
- `vne_erusolc{::noitacol_ro_noitcnuf_dnif::}` – reverse decode (reverse), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. demangle symbols, separate crate functions from std/core/alloc – rustc markers in binary
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 15 candidate byte arrays/constants in data sections
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x15058', '0x51494'], failure refs ['0x14fc6', '0x1505f', '0x151f4']
