# Utilidades para escribir bancos de preguntas originales.
# q(tema, enunciado, correcta|[correctas], [incorrectas], explicación)  -> opción única o múltiple
# o(tema, enunciado, [pasos en orden correcto], explicación)           -> ordenación (el reproductor mezcla los pasos)
# s(tema, enunciado, [(etiqueta, [opciones], correcta)], explicación) -> un select por destino (hotspot / arrastrar y soltar)
# build(PREFIJO, archivo, comentario, lista) escribe el data-*.js con un orden de opciones determinista.
import json,zlib,random
from collections import Counter
def q(t,text,good,bad,n,code=None):
    good=good if isinstance(good,list) else [good]
    d=dict(t=t,q=text,good=good,bad=bad,n=n)
    if code: d['code']=code
    return d
def o(t,text,steps,n,code=None):
    d=dict(t=t,q=text,ord=True,steps=steps,n=n)
    if code: d['code']=code
    return d
def s(t,text,targets,n,code=None):
    d=dict(t=t,q=text,sel=[dict(l=l,o=opts,c=opts.index(c)) for l,opts,c in targets],n=n)
    if code: d['code']=code
    return d
def build(pre,out,comment,items):
    rnd=random.Random(zlib.crc32(pre.encode()))
    rows=[]
    for it in items:
        if it.get('sel'):
            rows.append(dict(q=it['q'],o=[],c=[],sel=it['sel'],t=it['t'],n=it['n'],**({'code':it['code']} if it.get('code') else {}))); continue
        if it.get('ord'):
            rows.append(dict(q=it['q'],ord=True,o=it['steps'],c=[],t=it['t'],n=it['n'],**({'code':it['code']} if it.get('code') else {}))); continue
        opts=it['good']+it['bad']; assert len(set(opts))==len(opts),it['q']
        idx=list(range(len(opts)))
        if it.get('fixed'): idx=[opts.index(x) for x in it['fixed']]  # orden de visualización fijo
        else: rnd.shuffle(idx)
        rows.append(dict(q=it['q'],o=[opts[i] for i in idx],c=sorted(idx.index(i) for i in range(len(it['good']))),t=it['t'],n=it['n'],**({'code':it['code']} if it.get('code') else {})))
    lines=['// '+comment,'// c = índices correctos (0-based). t = tema. n = explicación. ord:true = ordenar los pasos (o está en el orden correcto).','const %s_Q = ['%pre]
    lines+=[json.dumps(r,ensure_ascii=False)+',' for r in rows]+['];','const %s_E = [];'%pre]
    open(out,'w',encoding='utf8').write('\n'.join(lines)+'\n')
    print(out,len(rows),'preguntas',dict(Counter(r['t'] for r in rows)))
