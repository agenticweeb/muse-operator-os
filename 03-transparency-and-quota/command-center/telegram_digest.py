#!/usr/bin/env python3
import json,os,urllib.request
# Set RELAY_URL and RELAY_SECRET in environment/secure store. Never hardcode secrets.
data=json.load(open(os.path.join(os.path.dirname(__file__),'data.json')))
text='Lanes: '+', '.join(f"{x['lane']}={x['status']}/${x['sales_usd']}" for x in data['lanes'])
if os.environ.get('DRY_RUN'): print(text); raise SystemExit
req=urllib.request.Request(os.environ['RELAY_URL']+'/notify',data=json.dumps({'text':text}).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+os.environ['RELAY_SECRET'],'User-Agent':'Mozilla/5.0'})
print(urllib.request.urlopen(req,timeout=30).status)
