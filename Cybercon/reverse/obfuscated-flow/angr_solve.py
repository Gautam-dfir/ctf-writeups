import angr, claripy, sys
p=angr.Project('files/challenge',auto_load_libs=False)
flag=[claripy.BVS(f'f{i}',8) for i in range(47)]
data=claripy.Concat(*flag,claripy.BVV(b'\n'))
st=p.factory.entry_state(stdin=angr.SimFileStream(name='stdin',content=data,has_end=True),add_options={angr.options.LAZY_SOLVES,angr.options.ZERO_FILL_UNCONSTRAINED_MEMORY,angr.options.ZERO_FILL_UNCONSTRAINED_REGISTERS})
for i,c in enumerate(b'hiCTF{'): st.solver.add(flag[i]==c)
st.solver.add(flag[46]==ord('}'))
for c in flag[6:46]: st.solver.add(c>=0x20,c<0x7f)
sm=p.factory.simgr(st)
sm.explore(find=0x401b8f,avoid=[0x401533,0x401570],step_func=None)
print(sm)
if sm.found:
    s=sm.found[0]
    print(s.solver.eval(data,cast_to=bytes))
    print(s.posix.dumps(1))
