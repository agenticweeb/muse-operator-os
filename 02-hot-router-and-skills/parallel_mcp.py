#!/usr/bin/env python3
# Stdlib only; curl transport (VM proxy breaks urllib chunked SSE reads).
import json,subprocess,time,sys
URL="https://mcp.parallel.ai/mcp"; n=0
def rpc(method,params=None):
 global n; n+=1; t=time.time()
 body=json.dumps({"jsonrpc":"2.0","id":n,"method":method,"params":params or {}})
 p=subprocess.run(["curl","-s","-w","\n%{http_code}","-X","POST",URL,"-H","Content-Type: application/json","-H","Accept: application/json, text/event-stream","-H","User-Agent: Mozilla/5.0","-d",body],capture_output=True,text=True,timeout=90)
 raw,_,code=p.stdout.rpartition("\n"); print(method,"HTTP",code,round(time.time()-t,2),"s")
 if code!="200": print(raw[:400]); return int(code or 0),None
 for line in raw.splitlines():
  if line.startswith("data:"): return 200,json.loads(line[5:])
 return 200,{"raw":raw[:400]}
def main():
 rpc("initialize",{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"parallel_mcp","version":"1"}})
 s,d=rpc("tools/list"); print("tools",[t["name"] for t in d["result"]["tools"]])
 s,d=rpc("tools/call",{"name":"web_search","arguments":{"objective":"Payhip creator fees December 2026","search_queries":["Payhip creator fees 2026"]}}); print(json.dumps(d)[:1500])
 s,d=rpc("tools/call",{"name":"web_fetch","arguments":{"urls":["https://payhip.com/pricing"],"objective":"creator fees"}}); print(json.dumps(d)[:1500])
if __name__=="__main__": main()
