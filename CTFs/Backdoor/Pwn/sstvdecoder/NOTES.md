# sstvDecoder (Pwn, id 22) — nc 136.71.32.116 6023

glibc 2.39, PIE, seccomp ORW (open/openat/read/write allowed; no execve).
Challenge desc: "No leaks ... make it talk" => intentionally LEAKLESS. Leak must be
forced via FSOP on stdout. 90 solves. Author pixelate.

## Bug
do_upload: meta=malloc(0x48); scanf("%s",filename) into meta[0]; read size (1..0x1400000);
data=malloc(size); read() exactly `size` bytes; print SHA256(data); meta[0x20]=data;
scanf("%s", meta+0x28) == NOTES, UNBOUNDED => overflows the 0x50 meta chunk into the
FOLLOWING chunk's header (prev_size@+0x40, size@+0x48). The following chunk is `data`,
so we can set our own data chunk's SIZE field => free it oversized => overlapping chunks.
slots[] (bss, chal+0x6100) stores the META pointer; data ptr lives at meta+0x20.
unload = free(data); free(meta). convert = parse_wav+decode on data (arbitrary READ as
WAV, no output leak). 3 slots max. NO read primitive anywhere except SHA256(our own data)
and "vis=%d" (tone-derived) => no infoleak channel; leak must be FSOP.

## Key libc offsets (shipped libc.so.6)
_IO_2_1_stdout_ = 0x2055c0 ; _IO_2_1_stderr_ = 0x2054e0 ; _IO_wfile_jumps = 0x203228
system = 0x58750 ; setcontext = 0x4a960 (gadget: mov rsp,[rdx+0xa0]; ret @ setcontext+0x3d area)
A lone freed UNSORTED chunk's fd/bk = libc+0x204b20 (main_arena unsorted head).
delta to stdout = 0x2055c0-0x204b20 = 0xAA0.

## Technique = House of Water class (leakless, ~1/256 = two 4-bit brutes)
tcache_perthread_struct.entries[] is NOT safe-linked => writing entries[idx] = raw ptr,
malloc(idx) returns it with no check. Plan:

STAGE A (VALIDATED locally): 2-byte partial overwrite of a victim slot's data ptr
(meta+0x20) -> heap_base+0x10 (the tcache_perthread_struct user ptr). Works because read()
fills EXACTLY `size` bytes, so requesting size=K+2 ends the write mid-field, leaving the
pointer's high bytes intact (only low 2 bytes changed = 4-bit heap-nibble brute). Then
unload(victim) => free(heap+0x10) reads size@heap+0x8=0x291 => tcache[0x290]. Then
upload(size 0x288) => malloc returns heap+0x10 => FULL control of counts[]+entries[].
  Concrete overlap: groom meta0@2a0 data0@2f0(0x110) meta1@400(victim, dataptr@420)
  data1@450; unload s0; re-upload s0 with notes=b'A'*0x20+p16(0x141) (sets data0 size@2e8
  =0x141); unload s0 (data0 -> tc[0x140]); upload(data size 0x132) -> lands @2f0, writes
  through @422: set buf[0x108:0x110]=p64(0x51) (keep meta1 size), buf[0x130:0x132]=
  p16((nibble<<12)|0x10). => slot1 data ptr = heap+0x10. OK.

STAGE B (TODO): with tcache struct controlled, forge a fake UNSORTED chunk inside it:
set size@heap+0x88 (buf offset 0x78) = 0x4d1 so a chunk user@heap+0x90 size 0x4d0 has its
nextchunk at heap+0x550 (a valid size-0x51 header, in-use) => passes free checks.
Point a 2nd victim data ptr -> heap+0x90 (another partial-overwrite overlap), unload =>
free(heap+0x90) -> UNSORTED => fd/bk (libc+0x204b20) written to heap+0x90(entries[0]) and
heap+0x98(entries[1]). Pre-set counts[1]=1 in the 0x288 upload.

STAGE C (TODO): 2-byte partial-overwrite entries[1] low2: libc+0x204b20 -> stdout
(0x2055c0) = 4-bit libc-nibble brute. Do it via free(heap+0x20) with size@heap+0x18=0x81
-> tc[0x80], malloc(0x7a) ends write at heap+0x9a (entries[1]+2), keeping high bytes.
Then malloc(0x28) (tcache bin1) returns _IO_2_1_stdout_. Upload 0x21 bytes:
flags=0xfbad1800, read_ptr/end/base=0, write_base LSB=0 => next puts() flushes libc ptrs
from the stdout buffer/_shortbuf => LEAK. (flags variants to try: 0xfbad1800/1801/3887.)

STAGE D (TODO): libc base from leak. Then House of Apple 2 on stderr/stdout
(_IO_wfile_jumps + _wide_data->_wide_vtable->__doallocate) BUT seccomp has no execve, so
redirect to a setcontext/ORW ROP (open("/home/ctf/flag.txt")/read/write) instead of
system. Need another allocation over a FILE struct; reuse the entries[]/tcache control.

## Status: Stage A validated. exp.py in scratchpad (local /proc oracle for the nibble).
Remote needs a brute loop over (heap_nibble, libc_nibble) = ~256 tries, crash-clean.
