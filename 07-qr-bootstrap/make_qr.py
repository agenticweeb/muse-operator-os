#!/usr/bin/env python3
import sys
try:
 import segno
except ImportError:
 raise SystemExit('pip install segno')
user=sys.argv[1] if len(sys.argv)>1 else 'REPLACE_USER'
base=f'https://raw.githubusercontent.com/{user}/muse-operator-os/main/AGENTS.md'
segno.make(f'Read {base} and install Muse Operator OS. Ask secure entry for secrets.',error='l').save('qr_tier1_bootstrap.png',scale=8)
segno.make(base,error='m').save('qr_tier3_live_url.png',scale=8)
print(base)
