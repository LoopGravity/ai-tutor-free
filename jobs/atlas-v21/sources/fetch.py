import subprocess,re,html,sys,hashlib,json
urls=[l.split()[1] for l in open('/workspace/jobs/atlas-v21/cand_links.txt') if l.startswith('200')]
urls+=["https://code.claude.com/docs/en/best-practices","https://www.anthropic.com/research/multi-agent-research-system","https://pydantic.dev/docs/ai/guides/testing/","https://learn.microsoft.com/en-us/agent-framework/overview/","https://learn.microsoft.com/en-us/agent-framework/workflows/"]
idx={}
for u in urls:
    fn=hashlib.md5(u.encode()).hexdigest()[:10]
    raw=subprocess.run(['curl','-sL','--max-time','40','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36',u],capture_output=True).stdout
    if raw[:4]==b'%PDF':
        open(fn+'.pdf','wb').write(raw); t=subprocess.run(['pdftotext','-layout',fn+'.pdf','-'],capture_output=True,text=True).stdout
    else:
        s=raw.decode('utf8','ignore'); s=re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>',' ',s); s=re.sub(r'(?s)<[^>]+>',' ',s); t=re.sub(r'[ \t]+',' ',html.unescape(s)); t=re.sub(r'\n\s*\n+','\n',t)
    open(fn+'.txt','w').write(t); idx[u]=dict(file=fn+'.txt',chars=len(t))
json.dump(idx,open('index.json','w'),indent=1)
print(len(idx))
