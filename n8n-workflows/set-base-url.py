#!/usr/bin/env python3
"""usage: python3 set-base-url.py https://YOUR-N8N-HOST
Rewrites the webhook base URL inside every workflow file in this folder."""
import sys,glob,os
new=sys.argv[1].rstrip('/')
here=os.path.dirname(os.path.abspath(__file__))
for f in glob.glob(os.path.join(here,'*.json')):
    s=open(f,encoding='utf-8').read().replace('https://YOUR-N8N-HOST',new)
    open(f,'w',encoding='utf-8').write(s)
print('done ->',new)
