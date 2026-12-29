# Importa las preguntas de AWS Cloud Practitioner desde aws.json (volcado del xlsx de Drive) y las clasifica por tema.
# Uso: python3 scripts/import_aws.py ruta/aws.json  -> escribe data-aws.js
import json,re,sys,os,collections
src=sys.argv[1] if len(sys.argv)>1 else 'aws.json'
d=json.load(open(src,encoding='utf8'))
clean=lambda s:re.sub(r'\s+',' ',(s or '').replace('\xa0',' ')).strip()
RULES=[
 ('Soporte y planes de AWS',r'support plan|technical account manager|\bTAM\b|concierge|trusted advisor|professional services|rePost|business support|enterprise support|developer support|basic support|partner network|\bAPN\b|marketplace|training and certification|solutions architect|infrastructure event management|soporte'),
 ('Facturación, precios y costos',r'cost explorer|cost allocation|cost and usage|cost optimi|total cost|\bcost\b.*\b(reduc|lower|save)|pric|billing|\bbill\b|budget|invoice|savings plan|reserved|spot instance|pay-as-you-go|pay as you|consolidated|\btco\b|free tier|precio|factur|presupuesto|discount|capex|opex|costo total|coste total|ahorro|reduc\w* (los )?costos?'),
 ('Responsabilidad compartida y cumplimiento',r'shared responsibility|responsibility of aws|customer.s responsibility|compliance|artifact|audit|cumplimiento|responsabilidad|gdpr|hipaa|\bpci\b|data sovereignty|data residency|regulat|abuse|abuso'),
 ('Seguridad e identidad',r'\biam\b|identity|\bmfa\b|multi-factor|root user|password|access key|encrypt|\bkms\b|key management|cloudhsm|shield|\bwaf\b|firewall|guardduty|inspector|macie|security group|network acl|cognito|secrets manager|\bsso\b|single sign|cloudtrail|least privilege|permission|vulnerab|ddos|threat|detective|security hub|seguridad|cifrad|contraseña|\bpolicy\b|policies'),
 ('Bases de datos',r'database|\brds\b|dynamodb|aurora|redshift|elasticache|neptune|documentdb|\bsql\b|nosql|data warehouse|relational|base de datos|memcached|redis|timestream|qldb|keyspaces|\bdms\b'),
 ('Almacenamiento',r'storage|\bs3\b|glacier|\behs\b|\bebs\b|\befs\b|fsx|snow|backup|bucket|volume|archiv|almacen|durab|datasync|file system'),
 ('Redes y entrega de contenido',r'\bvpc\b|route 53|cloudfront|direct connect|subnet|\bvpn\b|network|latency|\bcdn\b|content delivery|edge location|load balanc|\belb\b|api gateway|global accelerator|\bdns\b|internet gateway|nat gateway|peering|transit gateway|\bredes?\b|latencia|balanceador'),
 ('Infraestructura global',r'region|availability zone|\baz\b|local zone|wavelength|outposts|global infrastructure|data center|regi[oó]n|zona de disponibilidad|zonas de disponibilidad|fault toleran|high availab|disaster|resilien|alta disponibilidad'),
 ('Cómputo y contenedores',r'ec2|lambda|serverless|container|\becs\b|\beks\b|fargate|elastic beanstalk|lightsail|\bbatch\b|auto scaling|instance|compute|virtual machine|\bami\b|app runner|cómputo|instancia'),
 ('Migración y transferencia',r'migrat|migraci|snowball|snowmobile|application discovery|cloud adoption|\bcaf\b'),
 ('Monitoreo, gestión y automatización',r'cloudwatch|cloudformation|systems manager|\bconfig\b|organizations|control tower|service catalog|opsworks|health dashboard|personal health|service health|monitor|infrastructure as code|\bcli\b|\bsdk\b|management console|cloud9|codepipeline|codecommit|codedeploy|codebuild|devops|x-ray|eventbridge|\bsns\b|\bsqs\b|step functions|automat|license manager|well-architected tool|supervis|monitoreo'),
 ('IA, aprendizaje automático y analítica',r'machine learning|\bai\b|sagemaker|rekognition|polly|\blex\b|comprehend|transcribe|translate|textract|athena|kinesis|\bemr\b|quicksight|\bglue\b|analytics|bedrock|forecast|personalize|\biot\b|big data|data lake|lake formation|analítica|aprendizaje autom'),
 ('Principios de la nube y arquitectura',r'well-architected|pillar|elastic|scalab|agility|benefit|advantage|cloud computing|economies of scale|design principle|operational excellence|reliab|performance efficiency|sustainab|principio|elasticidad|ventaja|escalab|agilidad|loosely coupled|decouple|iaas|paas|saas|deployment model|public cloud|private cloud'),
]
def topic(stmt,opts):
    # primero el enunciado; si no hay coincidencia, las opciones
    for txt in (stmt,opts):
        for name,rx in RULES:
            if re.search(rx,txt,re.I): return name
    return 'Principios de la nube y arquitectura'
# Una misma pregunta aparece en varias hojas. Se elige la variante (enunciado + opciones + clave) que más se repite;
# las hojas con filas desalineadas (p. ej. "Test 1") quedan en minoría. Si hay empate, se prefiere la que tiene respuesta.
groups=collections.OrderedDict(); solo_es=[]
for sheet,rows in d.items():
    for r in rows[1:]:
        b=clean(r.get('B'))
        if not b:
            # filas solo en español (columna B vacía): se procesan aparte, al final
            if clean(r.get('C')): solo_es.append((sheet,r))
            continue
        sig=(tuple(clean(r.get(c)) for c in 'DEFGH'),clean(r.get('I')).replace(' ',''))
        g=groups.setdefault(b.lower(),collections.OrderedDict())
        g.setdefault(sig,dict(r=r,sheets=[]))['sheets'].append(sheet)
def pick(g):
    best=max(g.values(),key=lambda v:(bool(clean(v['r'].get('I'))),len(v['sheets'])))
    return dict(r=best['r'],ans=clean(best['r'].get('I')).replace(' ',''),n=len(best['sheets']),variants=len(g))
groups={k:pick(g) for k,g in groups.items()}
out=[];skipped=[];seen_es=set()
for key,g in groups.items():
    r=g['r']; stmt=clean(r.get('C')) or clean(r.get('B'))
    opts=[clean(r.get(c)) for c in 'DEFGH']; opts=[o for o in opts if o]
    c=['ABCDE'.index(x) for x in g['ans'] if x in 'ABCDE']
    if not c or max(c)>=len(opts): skipped.append(key[:60]); continue
    k2=(stmt.lower(),tuple(sorted(opts[i].lower() for i in c)))
    if k2 in seen_es: continue  # misma pregunta en español con distinto enunciado en inglés
    seen_es.add(k2)
    out.append(dict(q=stmt,o=opts,c=c,t=topic(clean(r.get('B'))+' '+stmt,' '.join(opts))))
# --- explicaciones, correcciones y preguntas de las diapositivas ---
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'bank_src'))
from aws_notes import NOTES,NOTES_SOLO_ES,GLOSARIO,norm
from aws_slides import SLIDES
for sheet,r in solo_es:
    opts=[clean(r.get(c)) for c in 'DEFGH']; opts=[o for o in opts if o]
    c=['ABCDE'.index(x) for x in clean(r.get('I')).replace(' ','') if x in 'ABCDE']
    stmt=clean(r.get('C'))
    out.append(dict(q=stmt,o=opts,c=c,t=topic(stmt,' '.join(opts))))
NOTES=NOTES+NOTES_SOLO_ES
assert len(NOTES)==len(out),(len(NOTES),len(out))
final=[]
for i,(x,note) in enumerate(zip(out,NOTES)):
    kw,n=note[0],note[1]; fx=note[2] if len(note)>2 else {}
    assert kw.lower() in x['q'].lower(),(i,kw,x['q'][:80])
    if fx.get('skip'): continue
    for a,b in fx.get('rep',{}).items():
        k=x['o'].index(a); x['o'][k]=b
    for a,b in fx.get('rep_last',{}).items():
        k=len(x['o'])-1-x['o'][::-1].index(a); x['o'][k]=b
    if 'o' in fx: x['o']=fx['o']; x['c']=fx['c']
    if 'ans' in fx: x['c']=[x['o'].index(fx['ans'])]
    assert len(set(x['o']))==len(x['o']),(i,x['o'])
    good=[x['o'][k] for k in x['c']]
    if len(n.split(' Nota:')[0])<90:
        extra=[f"«{g}»: {GLOSARIO[norm(g)]}." for g in good if norm(g) in GLOSARIO]
        if extra: n=n.split(' Nota:')[0]+' '+' '.join(extra)+(' Nota:'+n.split(' Nota:',1)[1] if ' Nota:' in n else '')
    oth=[f"«{b}»: {GLOSARIO[norm(b)]}." for k,b in enumerate(x['o']) if k not in x['c'] and norm(b) in GLOSARIO]
    if oth: n+=' Las demás opciones: '+' '.join(oth)
    x['n']=n; final.append(x)
out=final+SLIDES
js=['// AWS Certified Cloud Practitioner. Fuente: Drive/kiro-acceso/AWS/Test CLSAN30.xlsx (preguntas únicas, clave de respuestas del archivo revisada) + diapositivas del AWS Student Builder Group (Drive/kiro-acceso/AWS). n = explicación basada en la documentación de AWS.',
    '// c = índices correctos (0-based). t = tema. Si c tiene más de 1 elemento, es selección múltiple. ord:true = ordenar (o en el orden correcto).','const AWS_Q = [']
for x in out:
    js.append(json.dumps({k:x[k] for k in ('q','ord','o','c','t','n') if k in x},ensure_ascii=False)+',')
js+=['];','const AWS_E = [];']
open('data-aws.js','w',encoding='utf8').write('\n'.join(js)+'\n')
print(len(out),'preguntas; omitidas',skipped)
for t,n in collections.Counter(x['t'] for x in out).most_common(): print(n,t)
