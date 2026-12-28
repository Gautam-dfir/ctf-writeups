# Reverse engineering report: `t15_rust`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=c9eb71deaae99ddf2c59f5adb30dce5356633285, with debug_info, not stripped |
| Format | elf |
| Size | 4349088 |
| SHA-256 | 04a96305d03156acd583b616aa054bff7417da04e371b15fabf506ea6b5ce589 |
| MD5 | 4248b9faa595787eafab9c42d0ac49bc |
| Architecture | x86_64 64-bit little |
| Entry point | 0x14af0 |
| main() | 0x15150 |
| Language/compiler | rust, c++ / rustc version 1.96.0 (ac68faa20 2026-05-25); Linker: LLD 22.1.2 (/checkout/src/llvm-project/llvm 1cb4e3833c1919c2e6fb579a23ac0e2b22587b7e) |
| Stripped | False |
| Static | False |
| Entropy | 5.9483 |
| Suspected category | basic |
| Analysis time | 7.54 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{rust_4dd_13}` | t15_rust::main@0x14cc0 | char-by-char compare reconstruction (capstone) | - / 0x14fd7 | identity |
| low | unverified | `vne_erusolc{::desac_neht_elbarongi_esac::esacrewol_ot::}` | decoded from 'try_rfold<core::str::iter::Chars, (), co' | reverse decode | 0x237783 / - | reverse |
| low | unverified | `vne_erusolc{::ridhcdda_nwaps_xisop_teg::nwaps_xisop::}` | decoded from 'or_else<unsafe extern "C" fn(*mut libc::' | reverse decode | 0x276922 / - | reverse |
| low | unverified | `vne_erusolc{::dekcehcnu_txen_gnitacollaed::}` | decoded from 'replace<alloc::collections::btree::node:' | reverse decode | 0x3171df / - | reverse |
| low | unverified | `vne_erusolc{::noitacol_ro_noitcnuf_dnif::}` | decoded from 'resume<core::result::Result<(core::optio' | reverse decode | 0x200c09 / - | reverse |
| low | unverified | `vne_erusolc{::kcab_tnenopmoc_txen_esrap::}` | decoded from 'rposition<u8, std::path::{impl#10}::pars' | reverse decode | 0x20557c / - | reverse |
| low | unverified | `unreachable{invalid syntax}` | strings:.rodata | string extraction (ascii) | 0x9d90 / 0x9d90 | none |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Reconstructed logic

- **char-by-char comparison** in `t15_rust::main`: `flag{rust_4dd_13}` (coverage 1.0) 

## 4. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 8.0 | high | signal char_checks=True; signal many_printable_cmps=True; reconstruction of type char-by-char |
| Custom VM / bytecode interpreter | advanced | 5.0 | medium | signal vm_dispatch=True; hypothesis vm-interpreter |
| Password comparison via libc compare | basic | 4.0 | low | imports ['bcmp']; string '_RINvNtNtCs27Vx93FoQ6z_4core3ptr8metadata18from_raw_parts_mu' |
| Control-flow flattening / OLLVM | advanced | 4.0 | low | signal cff_suspected=True |
| Anti-debugging indicators | advanced | 3.0 | medium | hypothesis anti-debugging |
| Rust binary | platform | 3.0 | medium | language ['rust'] |

## 5. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `t15_rust::main` | 0x14cc0 | 48.0 | references success message; references failure message; 17 byte-vs-constant compares (char-by-char check); bit shifts/rotations |
| 2 | `_RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with_globalNCNvB6_7resolves_0EBc_` | 0x18ad4 | 13.12 | references failure message; references flag-like string; calls compare function(s): bcmp; 18 byte-vs-constant compares (char-by-char check) |
| 3 | `_RNvMs_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB4_7Context3new` | 0x33eb1 | 9.07 | references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check); 3 xor operations |
| 4 | `_RINvMNtNtCs27Vx93FoQ6z_4core4cell4onceINtB3_8OnceCellINtNtB7_6result6ResultNtNtCsfCSSsdgYu36_9addr2line4line5LinesNtNtCs8clXCmsS0Ah_5gimli4read5ErrorEE8try_initNCINvB2_11get_or_initNCINvMB1d_NtB1d_9LazyLines6borrowINtNtB1Q_12endian_slice11EndianSliceNtNtB1S_9endianity12LittleEndianEE0E0zECs75vJTIYSa2J_3std` | 0x169a0 | 8.68 | references failure message; 12 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations |
| 5 | `main` | 0x15150 | 8.0 | is main() |
| 6 | `_RNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB5_7Printer11print_const` | 0x486a4 | 8.0 | references failure message; references flag-like string; 3 byte-vs-constant compares (char-by-char check); 23 loop(s) |
| 7 | `_RNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB5_7Printer10print_path` | 0x47a7a | 7.9 | references failure message; references flag-like string; 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations |
| 8 | `_RNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB5_7Printer10print_type` | 0x48195 | 7.88 | references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check); 27 loop(s) |
| 9 | `_RNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB5_7Printer9print_pat` | 0x4940c | 7.88 | references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check); 7 loop(s) |
| 10 | `_RINvMNtNtCs27Vx93FoQ6z_4core4cell4onceINtB3_8OnceCellINtNtB7_6result6ResultINtNtCsfCSSsdgYu36_9addr2line8function9FunctionsINtNtNtCs8clXCmsS0Ah_5gimli4read12endian_slice11EndianSliceNtNtB24_9endianity12LittleEndianEENtB22_5ErrorEE8try_initNCINvB2_11get_or_initNCNvMB1e_INtB1e_13LazyFunctionsB1X_E6borrow0E0zECs75vJTIYSa2J_3std` | 0x15aa0 | 7.42 | references failure message; 2 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations |
| 11 | `_RNvMNtNtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimli3elfNtB4_7Mapping9new_debug` | 0x2c080 | 7.0 | calls compare function(s): bcmp; 4 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 13 loop(s) |
| 12 | `_RINvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB6_7Printer14print_sep_listNvB2_15print_dyn_traitEB8_` | 0x45d3f | 6.88 | references failure message; references flag-like string; 3 byte-vs-constant compares (char-by-char check); 4 loop(s) |
| 13 | `_RNCNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB7_7Printer10print_type0B9_` | 0x466a1 | 6.75 | references failure message; references flag-like string; 4 byte-vs-constant compares (char-by-char check); 2 loop(s) |
| 14 | `_RINvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB6_7Printer14print_sep_listNvB2_17print_generic_argEB8_` | 0x45f99 | 6.5 | references failure message; references flag-like string; 3 byte-vs-constant compares (char-by-char check); 1 loop(s) |
| 15 | `_RNvMs4_NtCscOqxljlTmDb_14rustc_demangle2v0NtB5_7Printer30print_path_maybe_open_generics` | 0x492c5 | 6.5 | references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check); 2 loop(s) |

## 6. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0xbeb | 0xbeb | .dynstr | `_Unwind_Resume` | - |
| 0xc5e | 0xc5e | .dynstr | `_Unwind_GetIP` | - |
| 0xc90 | 0xc90 | .dynstr | `_Unwind_GetTextRelBase` | - |
| 0xca7 | 0xca7 | .dynstr | `_Unwind_GetDataRelBase` | - |
| 0xd25 | 0xd25 | .dynstr | `_Unwind_Backtrace` | - |
| 0xdd5 | 0xdd5 | .dynstr | `pthread_key_create` | - |
| 0xde8 | 0xde8 | .dynstr | `pthread_key_delete` | - |
| 0xe59 | 0xe59 | .dynstr | `_Unwind_GetLanguageSpecificData` | - |
| 0xe79 | 0xe79 | .dynstr | `_Unwind_GetIPInfo` | - |
| 0xe8b | 0xe8b | .dynstr | `_Unwind_GetRegionStart` | - |
| 0xea2 | 0xea2 | .dynstr | `_Unwind_SetGR` | - |
| 0xeb0 | 0xeb0 | .dynstr | `_Unwind_SetIP` | - |
| 0xebe | 0xebe | .dynstr | `_Unwind_RaiseException` | - |
| 0xed5 | 0xed5 | .dynstr | `_Unwind_DeleteException` | - |
| 0x7b70 | 0x7b70 | .rodata | `called 'Result::unwrap()' on an 'Err' valueflag: ` | t15_rust::main |
| 0x7bb9 | 0x7bb9 | .rodata | ` bytes failed` | - |
| 0x7d5b | 0x7d5b | .rodata | ` right' failed: ` | - |
| 0x7d79 | 0x7d79 | .rodata | ` right: ` | - |
| 0x7ee8 | 0x7ee8 | .rodata | ` right' failed` | - |
| 0x7f02 | 0x7f02 | .rodata | ` right: ` | - |
| 0x8148 | 0x8148 | .rodata | `)failed to allocate an alternative stack: ` | _RNvNtNtNtNtNtCs75vJTIYSa2J_3std3sys3pal4unix14stack_overflow3imp12make_handler |
| 0x855c | 0x855c | .rodata | `failed printing to ` | - |
| 0x8826 | 0x8826 | .rodata | `9internal error: entered unreachable code: str::from_utf8(` | _RNvXNtNtNtCs27Vx93FoQ6z_4core4iter7sources7from_fnINtB2_6FromFnNCNvMs1_NtCscOqx |
| 0x88cf | 0x88cf | .rodata | `5fatal runtime error: failed to initiate panic, error ` | _RNvCsGIExRX8pES_7___rustc10rust_panic |
| 0x892a | 0x892a | .rodata | `G bytes failed` | - |
| 0x8b5e | 0x8b5e | .rodata | `/failed to set up alternative stack guard page: ` | _RNvNtNtNtNtNtCs75vJTIYSa2J_3std3sys3pal4unix14stack_overflow3imp12make_handler |
| 0x917e | 0x917e | .rodata | `Wrong!` | t15_rust::main |
| 0x9185 | 0x9185 | .rodata | `Correct!` | t15_rust::main |
| 0x9d10 | 0x9d10 | .rodata | `.gnu_debugaltlinm]` | _RNvMNtNtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimli3elfNtB4_7Mapping9n |
| 0x9d90 | 0x9d90 | .rodata | `.debug_types.dwohost unreachable{invalid syntax}invalid filenameA4` | _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with |
| 0x9d90 | 0x9d90 | .rodata | `.debug_types.dwohost unreachable{invalid syntax}invalid filenameA4ݛ` | - |
| 0x9e10 | 0x9e10 | .rodata | `             at 																.debug_macro.dwoStripPrefixErrorPermissionDenied` | _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with |
| 0xab54 | 0xab54 | .rodata | `reentrant initassertion failed: match track_edge_idx {` | _RINvMNtNtCs27Vx93FoQ6z_4core4cell4onceINtB3_8OnceCellINtNtB7_6result6ResultINtN |
| 0xab8b | 0xab8b | .rodata | `    LeftOrRight::Left(idx) => idx <= old_left_len,` | - |
| 0xabbe | 0xabbe | .rodata | `    LeftOrRight::Right(idx) => idx <= right_len,` | - |
| 0xabef | 0xabef | .rodata | `}assertion failed: new_left_len <= CAPACITYassertion failed: self.height > 0stre` | _RINvMs10_NtNtNtCsgW8esjfipvk_5alloc11collections5btree4nodeINtB7_16BalancingCon |
| 0xacf0 | 0xacf0 | .rodata | `internal error: entered unreachable codefile name contained an unexpected NUL by` | _RINvMs10_NtNtNtCsgW8esjfipvk_5alloc11collections5btree4nodeINtB7_16BalancingCon |
| 0xaebe | 0xaebe | .rodata | `<unnamed>__rust_end_short_backtrace__rust_begin_short_backtraces.debug_abbrev.dw` | _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with |
| 0xb0ba | 0xb0ba | .rodata | `mid > lencalled 'Result::unwrap()' on an 'Err' valuefatal runtime error: asserti` | _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with |
| 0xb13b | 0xb13b | .rodata | `too many active read locks on RwLockassertion failed: is_unlocked(state)/Once in` | _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with |

**Decoded strings:**

- reverse: `{recursion limit reached}?`fmt::Error`s should be ` → `.@...!46f23fezisu46u23u61u8uezisi46i23i61i8i)(rtsllun! | =..'x0 = }  { {eslaf_,(`
- reverse: `{closure#0}<&std::backtrace_rs::symbolize::gimli::` → `>>}0#vne_erusolc{::amvs_ot_amva::}2#lpmi{::ilmig::ezilobmys::sr_ecartkcab::dts t`
- reverse: `try_fold<std::path::Components, (), core::iter::tr` → `>>)( ,>gniredrO::pmc::eroc ,)(<wolFlortnoC::wolf_lortnoc::spo::eroc<wolFlortnoC:`
- reverse: `median3<addr2line::line::LineSequence, alloc::slic` → `>>>>naidnEelttiL::ytinaidne::ilmig<ecilSnaidnE::ecils_naidne::daer::ilmig<}1#vne`
- reverse: `merge_down<addr2line::line::LineSequence, alloc::s` → `>>>>naidnEelttiL::ytinaidne::ilmig<ecilSnaidnE::ecils_naidne::daer::ilmig<}1#vne`
- reverse: `merge_up<addr2line::function::FunctionAddress, all` → `>>>>naidnEelttiL::ytinaidne::ilmig<ecilSnaidnE::ecils_naidne::daer::ilmig<}1#vne`
- reverse: `partition<std::backtrace_rs::symbolize::gimli::elf` → `>>}3#vne_erusolc{::esrap::}1#lpmi{::fle::ilmig::ezilobmys::sr_ecartkcab::dts ,46`
- reverse: `call_once<std::sync::once::{impl#2}::call_once_for` → `>)etatSecnO::ecno::cnys::dts&( ,>>! ,>}0#vne_erusolc{::tuodts::oidts::oi::dts ,>`
- reverse: `cvt_r<isize, std::sys::process::unix::unix::{impl#` → `>}0#vne_erusolc{::dfdip_dnes::}0#lpmi{::xinu::xinu::ssecorp::sys::dts ,ezisi<r_t`
- reverse: `cvt_r<i32, std::sys::fs::unix::{impl#20}::fsync::{` → `>}0#vne_erusolc{::cnysf::}02#lpmi{::xinu::sf::sys::dts ,23i<r_tvc`
- reverse: `load<gimli::read::unit::DebugTypes<gimli::read::en` → `>)( ,}0#vne_erusolc{::wen::}1#lpmi{::ilmig::ezilobmys::sr_ecartkcab::dts tum& ,>`
- reverse: `load<gimli::read::loclists::DebugLoc<gimli::read::` → `>)( ,}1#vne_erusolc{::wen::}1#lpmi{::ilmig::ezilobmys::sr_ecartkcab::dts tum& ,>`
- reverse: `load<gimli::read::rnglists::DebugRngLists<gimli::r` → `>rorrE::daer::ilmig ,}2#vne_erusolc{::wen::}1#lpmi{::ilmig::ezilobmys::sr_ecartk`
- reverse: `insertion_sort_shift_left<addr2line::unit::UnitRan` → `>>>>naidnEelttiL::ytinaidne::ilmig<ecilSnaidnE::ecils_naidne::daer::ilmig<}4#vne`
- reverse: `{closure#0}<std::path::Components, std::path::Comp` → `>>>stnenopmoC::htap::dts ,stnenopmoC::htap::dts<}0#vne_erusolc{::pmc::rotaretI::`
- reverse: `ok_or_else<&std::os::linux::process::PidFd, std::i` → `>}1#vne_erusolc{::dfdip::}0#lpmi{::txe_dlihc_xunil::xinu::xinu::ssecorp::sys::dt`
- reverse: `handle_ebadf<usize, std::io::stdio::{impl#2}::writ` → `>}0#vne_erusolc{::derotcev_etirw::}2#lpmi{::oidts::oi::dts ,ezisu<fdabe_eldnah`
- reverse: `{closure#0}<&std::io::IoSlice, usize, core::ops::c` → `>>>>>>>waRtuodtS::oidts::oi::dts<}4#vne_erusolc{::derotcev_etirw::}1#lpmi{::mihs`
- reverse: `{closure#0}<u8, std::backtrace_rs::symbolize::giml` → `>}1#vne_erusolc{::trats_esrap::rts_morf::}1#lpmi{::spamm_gninnur_esrap::ilmig::e`
- reverse: `median3_rec<std::backtrace_rs::symbolize::gimli::e` → `>>}3#vne_erusolc{::esrap::}1#lpmi{::fle::ilmig::ezilobmys::sr_ecartkcab::dts ,46`

## 7. Relevant constants (with origin)

- `.rodata+0x21a0` (bytes, 113 bytes, VA 0x9d10): `2e676e755f6465627567616c746c696e6d5dcbd62c50eb637841a657711b8bb9…`
- `.rodata+0x2220` (bytes, 97 bytes, VA 0x9d90): `2e64656275675f74797065732e64776f686f737420756e726561636861626c65…`
- `.rodata+0x22a0` (bytes, 112 bytes, VA 0x9e10): `2020202020202020202020202061742009090909090909090909090909090909…`
- `.rodata+0x2318` (bytes, 74 bytes, VA 0x9e88): `0100000001000000416464724e6f74417661696c61626c6539e4f7e95f6c1f1c…`
- `.rodata+0x2380` (bytes, 3706 bytes, VA 0x9ef0): `e133020070340200b434020027340200c134020003350200b2360200ee360200…`
- `.rodata+0x3220` (bytes, 160 bytes, VA 0xad90): `446561646c6f636b646561646c6f636bd320000068010000646561646c6f636b…`
- `.rodata+0x32c4` (bytes, 3677 bytes, VA 0xae34): `636f6465666f723c753132384b696e646d757420626f6f6c2f0000006b696e64…`
- `.rodata+0x43c8` (bytes, 185 bytes, VA 0xbf38): `38eeffff18dfffff53fbffff64fbffff73fbffff82fbffff94fbffffa5fbffff…`
- `.rodata+0x4485` (bytes, 93 bytes, VA 0xbff5): `617373657274696f6e206661696c65643a20656467652e686569676874203d3d…`
- `.rodata+0x44f0` (bytes, 20 bytes, VA 0xc060): `0101010102020202030303030404040405050505`
- `.rodata+0x4508` (bytes, 812 bytes, VA 0xc078): `617373657274696f6e206661696c65643a20696478203c204341504143495459…`
- `.rodata+0x4930` (bytes, 927 bytes, VA 0xc4a0): `ddfeffffe2feffffeefefffff9feffff8ce9ffff03ee030042f60300e3f20300…`
- `.rodata+0x4dc5` (bytes, 1245 bytes, VA 0xc935): `700007002d0101010201020101480b30151001650702060202010423011e1b5b…`
- `.rodata+0x52e4` (bytes, 51 bytes, VA 0xce54): `0202020202020202020202020202020202020202020202020202020202020303…`
- `.rodata+0x5323` (bytes, 1806 bytes, VA 0xce93): `0601010301040205070702080809020a050b020e04100111021205131c140115…`

## 8. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | True |
| NX | True |
| Canary | False |
| RELRO | full |
| FORTIFY | False |
| Stripped | False |
| Static | False |
| Debug info | True |
| RWX segments | [] |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

**Anomalies:**

- .init_array has 2 entries - code may run before main (anti-debug/decryption constructors)

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .interp | 0x2e0 | 0x2e0 | 28 | R-- | 3.941 |
| .note.ABI-tag | 0x2fc | 0x2fc | 32 | R-- | 1.561 |
| .note.gnu.build-id | 0x31c | 0x31c | 36 | R-- | 4.247 |
| .dynsym | 0x340 | 0x340 | 1656 | R-- | 0.97 |
| .gnu.version | 0x9b8 | 0x9b8 | 138 | R-- | 2.118 |
| .gnu.version_r | 0xa44 | 0xa44 | 288 | R-- | 3.29 |
| .gnu.hash | 0xb68 | 0xb68 | 28 | R-- | 0.806 |
| .dynstr | 0xb84 | 0xb84 | 1066 | R-- | 4.914 |
| .rela.dyn | 0xfb0 | 0xfb0 | 16512 | R-- | 2.39 |
| .rela.plt | 0x5030 | 0x5030 | 48 | R-- | 1.248 |
| .gcc_except_table | 0x5060 | 0x5060 | 11016 | R-- | 5.626 |
| .rodata | 0x7b70 | 0x7b70 | 23112 | R-- | 6.048 |
| .eh_frame_hdr | 0xd5b8 | 0xd5b8 | 4332 | R-- | 5.195 |
| .eh_frame | 0xe6a8 | 0xe6a8 | 21572 | R-- | 5.02 |
| .text | 0x14af0 | 0x13af0 | 256275 | R-X | 6.434 |
| .init | 0x53404 | 0x52404 | 23 | R-X | 3.915 |
| .fini | 0x5341c | 0x5241c | 9 | R-X | 2.503 |
| .plt | 0x53430 | 0x52430 | 48 | R-X | 3.169 |
| .tdata | 0x54460 | 0x52460 | 32 | RW- | 0.201 |
| .tbss | 0x54480 | 0x52480 | 48 | RW- | 0.0 |
| .fini_array | 0x54480 | 0x52480 | 8 | RW- | -0.0 |
| .init_array | 0x54488 | 0x52488 | 16 | RW- | -0.0 |
| .data.rel.ro | 0x54498 | 0x52498 | 7696 | RW- | 1.273 |
| .dynamic | 0x562a8 | 0x542a8 | 464 | RW- | 1.818 |
| .got | 0x56478 | 0x54478 | 2280 | RW- | -0.0 |
| .got.plt | 0x56d60 | 0x54d60 | 40 | RW- | 1.314 |
| .relro_padding | 0x56d88 | 0x54d88 | 632 | RW- | 0.0 |
| .tm_clone_table | 0x57d88 | 0x54d88 | 0 | RW- | 0.0 |
| .data | 0x57d88 | 0x54d88 | 2552 | RW- | 0.023 |
| .bss | 0x58780 | 0x55780 | 202 | RW- | 0.0 |
| .comment | 0x0 | 0x55780 | 169 | --- | 5.062 |
| .debug_abbrev | 0x0 | 0x55829 | 3952 | --- | 4.748 |
| .debug_info | 0x0 | 0x56799 | 1077931 | --- | 4.906 |
| .debug_aranges | 0x0 | 0x15da44 | 30464 | --- | 1.388 |
| .debug_ranges | 0x0 | 0x165144 | 453920 | --- | 1.489 |
| .debug_str | 0x0 | 0x1d3e64 | 1881029 | --- | 5.406 |
| .debug_line | 0x0 | 0x39f229 | 442981 | --- | 5.961 |
| .symtab | 0x0 | 0x40b490 | 25272 | --- | 2.847 |
| .shstrtab | 0x0 | 0x411748 | 417 | --- | 4.308 |
| .strtab | 0x0 | 0x4118e9 | 80243 | --- | 5.355 |

## 9. Hypotheses

- **anti-debugging** (low): Anti-debugging / anti-analysis indicators present
  - evidence: .init_array has 2 constructors
- **vm-interpreter** (medium): Custom virtual machine / bytecode interpreter suspected
  - evidence: t15_rust::main: dispatch on mem with 15 opcode values, 0 jump table(s), 13 loop(s)
  - evidence: rust_eh_personality: dispatch on mem with 3 opcode values, 4 jump table(s), 16 loop(s)
- **char-by-char** (high): Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
  - evidence: reconstruction of type char-by-char
- **vm-interpreter** (medium): Custom VM / bytecode interpreter
  - evidence: signal vm_dispatch=True
  - evidence: hypothesis vm-interpreter
- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['bcmp']
  - evidence: string '_RINvNtNtCs27Vx93FoQ6z_4core3ptr8metadata18from_raw_parts_mu'
- **control-flow-flattening** (low): Control-flow flattening / OLLVM
  - evidence: signal cff_suspected=True
- **anti-debugging** (medium): Anti-debugging indicators
  - evidence: hypothesis anti-debugging
- **rust-binary** (medium): Rust binary
  - evidence: language ['rust']

## 10. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, fo
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. demangle symbols, separate crate functions from std/core/alloc** _(module rust_analysis, outcome: pending)_
- Discovered: rustc markers in binary
- Why it matters: Rust binaries contain thousands of std/core functions; user code is a small fraction and names are mangled
- Evidence: rust; c++
- Expected: list of application functions (crate::...)
- If it fails: look for panic location strings (src/main.rs) which point to user code

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 15 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x21a0 len=113 H=5.11; .rodata+0x2220 len=97 H=4.84; .rodata+0x22a0 len=112 H=4.3; .rodata+0x2318 len=74 H=4.66; .rodata+0x2380 len=3706 H=5.14
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x15058', '0x51494'], failure refs ['0x14fc6', '0x1505f', '0x151f4']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 546 functions; input via stdin; length unknown (default 40)
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 11. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.09 |  |
| elf_analysis | ok | 0.2 |  |
| packing_detection | ok | 0.04 |  |
| strings | ok | 0.43 |  |
| decode_strings | ok | 0.16 |  |
| data_blobs | ok |  |  |
| rust_analysis | ok | 0.01 |  |
| static_capstone | ok | 0.66 |  |
| ghidra | skipped |  | quick mode |
| radare2 | skipped |  | quick mode |
| transformations | ok | 5.55 |  |
| vm_analysis | ok | 0.01 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok | 0.15 |  |
| flag_detection | ok | 0.08 |  |

## 12. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t15_rust
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t15_rust
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t15_rust
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t15_rust
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t15_rust
```

## 13. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t15_rust/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read t15_rust::main @ 0x14cc0 (score 48.0: references success message; references failure message; 17 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x14cc0. r2: `s 0x14cc0; pdf`.
3. Read _RINvMs0_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB6_5Cache11with_globalNCNvB6_7resolves_0EBc_ @ 0x18ad4 (score 13.12: references failure message; references flag-like string; calls compare function(s): bcmp). Ghidra: press G, enter 0x18ad4. r2: `s 0x18ad4; pdf`.
4. Read _RNvMs_NtNtNtCs75vJTIYSa2J_3std12backtrace_rs9symbolize5gimliNtB4_7Context3new @ 0x33eb1 (score 9.07: references failure message; references flag-like string; 2 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x33eb1. r2: `s 0x33eb1; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
7. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
8. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
9. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
10. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
11. [char-by-char] Undo any per-byte transform applied between the load and the compare
12. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
13. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3
14. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
15. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)
16. [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
17. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically
18. [rust-binary] Demangle; find <crate>::main; ignore core/alloc/std

## 14. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
