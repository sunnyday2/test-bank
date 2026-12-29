# Convierte un repo "quiz-player" (quiz.json + questions/*.json + scenarios/*.json) a un data-*.js del test-bank.
# Uso: python3 scripts/import_quiz_repo.py <repo_dir> <PREFIJO> <archivo_salida> "<comentario>" [modulo_extra.py con EXTRA=[...]]
# Importa opción única/múltiple y ordering (ord:true, o = pasos en el orden correcto). Omite matching (no soportado).
import json,sys,os,re
repo,pre,out,comment=sys.argv[1:5]
extra=sys.argv[5] if len(sys.argv)>5 else None
md=lambda s:re.sub(r'\*\*|`','',s)
quiz=json.load(open(os.path.join(repo,'quiz.json'),encoding='utf8'))
Q=[];E=[];skipped=[]
for f in quiz['questions']:
    d=json.load(open(os.path.join(repo,f),encoding='utf8'))
    if d.get('type')=='matching': skipped.append(f); continue
    if d.get('type')=='ordering':
        Q.append(dict(q=md(d['question']),ord=True,o=[md(x) for x in d['correctOrder']],c=[],t=d.get('category','General'),n=md(d.get('explanation',''))))
        continue
    o=d['options']
    item=dict(q=md(d['question']),o=[md(x['text']) for x in o],c=[i for i,x in enumerate(o) if x['correct']],t=d.get('category','General'),n=md(d.get('explanation','')))
    if d.get('caseStudy'):
        cs=json.load(open(os.path.join(repo,d['caseStudy']),encoding='utf8'))
        item['code']='\n\n'.join(md(t['title'])+'\n'+md(t['content']) for t in cs['tabs'])
    Q.append(item)
if extra:
    import importlib.util
    sp=importlib.util.spec_from_file_location('extra',extra); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); Q+=m.EXTRA
j=lambda x:json.dumps(x,ensure_ascii=False)
lines=['// '+comment,'const %s_Q = ['%pre]+[j(x)+',' for x in Q]+['];','const %s_E = [];'%pre]
open(out,'w',encoding='utf8').write('\n'.join(lines)+'\n')
print(len(Q),'preguntas; omitidas:',skipped)
