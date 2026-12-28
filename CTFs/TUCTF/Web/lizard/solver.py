import json, time, websocket
ws = websocket.create_connection("wss://lizard.tuctf.com/ws", timeout=20)
ws.send(json.dumps({"type":"startGame"}))
ws.settimeout(2)
LO,HI=0.63,0.71
pressed=set(); score=0; combo=0; maxcombo=0; flag=None; t0=time.time(); last=0; hits=0; miss=0
while time.time()-t0<1400:
    try: d=json.loads(ws.recv())
    except websocket.WebSocketTimeoutException: continue
    except Exception as e: print("err",e); break
    ty=d.get("type"); st=d.get("state",{})
    if "score" in st: score=st["score"]; combo=st.get("combo",combo); maxcombo=max(maxcombo,combo)
    if ty=="hit": hits+=1
    elif ty=="miss": miss+=1
    if ty=="win":
        flag=d.get("flag"); print("WIN!",d.get("message"),"FLAG:",flag); break
    for lz in st.get("lizards",[]):
        if not lz.get("active"): continue
        pid=lz["id"]
        if pid in pressed: continue
        if LO<=lz["position"]<=HI:
            ws.send(json.dumps({"type":"keyPress","lane":lz["lane"],"time":int(time.time()*1000)}))
            pressed.add(pid)
    if len(pressed)>5000: pressed=set(list(pressed)[-800:])
    if time.time()-last>10:
        print(f"t={time.time()-t0:.0f} score={score} combo={combo} max={maxcombo} hits={hits} miss={miss}"); last=time.time()
print("FINAL score=",score,"maxcombo=",maxcombo,"flag=",flag)
ws.close()
