pip install dnfile
python3 - <<'EOF'
import dnfile
pe = dnfile.dnPE("vaultaudit.dll")
md = pe.net.mdtables
print("== Types / methods")
for t in md.TypeDef: print(" ", t.TypeNamespace, t.TypeName)
for m in md.MethodDef: print("   ", m.Name)
print("== User strings (#US)")
us = pe.net.user_strings
off = 1
while off < us.sizeof():
    try:
        s = us.get(off)
        if s is None: break
        txt = s.value if hasattr(s, "value") else s
        if txt: print(f"  {off:#x}: {txt!r}")
        off += s.raw_size if hasattr(s, "raw_size") else len(str(txt)) * 2 + 2
    except Exception: off += 1
print("== Static byte arrays (FieldRVA)")
for fr in md.FieldRva or []:
    rva = fr.Rva; data = pe.get_data(rva, 256)
    print(f"  {fr.Field.row.Name if fr.Field.row else '?'} @ {rva:#x}: {data[:128].hex()}")
print("== Resources")
for r in pe.net.resources or []:
    print(" ", r.name, len(r.data) if r.data else 0, (r.data or b"")[:64])
EOF
