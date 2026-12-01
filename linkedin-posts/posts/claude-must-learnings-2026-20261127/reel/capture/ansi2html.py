import sys,re,html
src=open(sys.argv[1]).read()
BASE=['#000000','#cd3131','#0dbc79','#e5e510','#2472c8','#bc3fbc','#11a8cd','#e5e5e5','#666666','#f14c4c','#23d18b','#f5f543','#3b8eea','#d670d6','#29b8db','#ffffff']
def c256(n):
    if n<16: return BASE[n]
    if n<232:
        n-=16; r,g,b=n//36,(n//6)%6,n%6; f=lambda v:0 if v==0 else 55+40*v
        return '#%02x%02x%02x'%(f(r),f(g),f(b))
    v=8+10*(n-232); return '#%02x%02x%02x'%(v,v,v)
st={}
out=[]
def span(t):
    if not t: return
    css=[]
    if 'fg' in st: css.append('color:'+st['fg'])
    if 'bg' in st: css.append('background:'+st['bg'])
    if st.get('b'): css.append('font-weight:700')
    if st.get('dim'): css.append('opacity:.6')
    if st.get('i'): css.append('font-style:italic')
    out.append('<span style="%s">%s</span>'%(';'.join(css),html.escape(t)) if css else html.escape(t))
pos=0
for m in re.finditer(r'\x1b\[([0-9;]*)m',src):
    span(src[pos:m.start()]); pos=m.end()
    p=[int(x) if x else 0 for x in m.group(1).split(';')] or [0]
    i=0
    while i<len(p):
        x=p[i]
        if x==0: st.clear()
        elif x==1: st['b']=1
        elif x==2: st['dim']=1
        elif x==3: st['i']=1
        elif x==22: st.pop('b',None); st.pop('dim',None)
        elif x==23: st.pop('i',None)
        elif 30<=x<=37: st['fg']=BASE[x-30]
        elif 90<=x<=97: st['fg']=BASE[x-90+8]
        elif x==39: st.pop('fg',None)
        elif 40<=x<=47: st['bg']=BASE[x-40]
        elif x==49: st.pop('bg',None)
        elif x in (38,48):
            k='fg' if x==38 else 'bg'
            if p[i+1]==5: st[k]=c256(p[i+2]); i+=2
            elif p[i+1]==2: st[k]='#%02x%02x%02x'%tuple(p[i+2:i+5]); i+=4
        i+=1
span(src[pos:])
body=''.join(out)
print('<!doctype html><meta charset=utf-8><style>html,body{margin:0;background:#1e1e1e}pre{margin:0;padding:28px 32px;font:20px/1.45 "SF Mono",Menlo,monospace;color:#e5e5e5;white-space:pre}</style><pre>'+body+'</pre>')
