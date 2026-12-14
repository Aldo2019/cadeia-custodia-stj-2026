"""Etapa 3: estatísticas do artigo (seções 4 e 5, Tab. 1 a 8, Apêndices C e D).

Saídas: resultados/03_corpus_807.json (processos recursais codificados) e resultados/03_estatisticas.json.
"""
from comum import RES
import json,re,collections as C,math,random,unicodedata
import numpy as np
from scipy.stats import fisher_exact,beta,chi2_contingency,chi2
from scipy.stats.contingency import odds_ratio,association
H=json.load(open(RES/'02_processos_2026.json',encoding='utf-8'))
orig=lambda r: r['Órgão julgador']=='Corte Especial' or re.search(r'\b(APn|Inq|QC|Rcl)\b',r['Processo'])
O=[r for r in H if orig(r)]; R=[r for r in H if not orig(r)]
N1={'AgRg no REsp 1.939.308/DF','AgRg no AgRg no HC 1.088.792/MS','AREsp 3.126.435/MT','AgRg no AREsp 3.063.566/ES','AgRg no HC 1.029.565/ES','AgRg no AREsp 3.086.527/MG','AREsp 3.035.755/SP','AgRg no RHC 235.625/SP','AREsp 3.028.845/PR','AREsp 3.132.918/RS','REsp 2.197.493/RS','AgRg no RHC 198.632/SC'}
N2={'AgRg no HC 1.014.212/ES','AgRg no AgRg no HC 1.041.340/RS','AgRg no AREsp 2.985.235/MT','AgRg no RHC 239.036/SP'}
for r in R:
    r['_n1']=r['Processo'] in N1; r['_n2']=r['Processo'] in N2; r['_nul']=r['_n1'] or r['_n2']
    if r['Processo']=='AgRg no RHC 228899/PI': r['_mer']=True  # rejeitada no mérito (STJ manteve prisão)
S={}
pct=lambda a,b:round(100*a/b,1) if b else 0.0
cp=lambda k,n:[round(100*x,1) for x in ((0 if k==0 else beta.ppf(.025,k,n-k+1)), beta.ppf(.975,k+1,n-k))]
n=len(R);M=sum(r['_mer'] for r in R);N=sum(r['_nul'] for r in R);Ns=sum(r['_n1'] for r in R)
S.update(n=n,orig=len(O),orig_mer=sum(r['_mer'] for r in O),M=M,N=N,Ns=Ns,naoap=n-M,rej=M-N,pM=pct(M,n),pN_tot=pct(N,n),ci_tot=cp(N,n),pN_mer=pct(N,M),ci_mer=cp(N,M),pNs_mer=pct(Ns,M),ci_s=cp(Ns,M),pnaoap=pct(n-M,n))
S['orig_list']=[r['Processo'] for r in O]
regs={'Norte':['AC','AM','AP','PA','RO','RR','TO'],'Nordeste':['AL','BA','CE','MA','PB','PE','PI','RN','SE'],'Centro-Oeste':['DF','GO','MS','MT'],'Sudeste':['ES','MG','RJ','SP'],'Sul':['PR','RS','SC']}
S['reg']={};S['uf']={}
for g,ufs in regs.items():
    s=[r for r in R if r['_uf'] in ufs];m=sum(r['_mer'] for r in s);k=sum(r['_nul'] for r in s)
    S['reg'][g]=dict(n=len(s),m=m,k=k,na=len(s)-m,rj=m-k,t5=sum(r['Órgão julgador'].startswith('T5') for r in s),t6=sum(r['Órgão julgador'].startswith('T6') for r in s))
    for u in ufs:
        s=[r for r in R if r['_uf']==u];m=sum(r['_mer'] for r in s);k=sum(r['_nul'] for r in s)
        S['uf'][u]=dict(n=len(s),m=m,k=k,na=len(s)-m,rj=m-k,t5=sum(r['Órgão julgador'].startswith('T5') for r in s),t6=sum(r['Órgão julgador'].startswith('T6') for r in s))
tu=[[v['m'],v['na']] for v in S['uf'].values() if v['n']>=10];S['uf_het_p']=chi2_contingency(tu)[1];S['uf_het_k']=len(tu)
S['tipo']={}
for t,cnt in C.Counter(r['Tipo de prova digital'] for r in R).most_common():
    s=[r for r in R if r['Tipo de prova digital']==t];m=sum(r['_mer'] for r in s);k=sum(r['_nul'] for r in s);S['tipo'][t]=dict(n=cnt,m=m,k=k)
ex=[[sum(r['_mer'] for r in R if r['Tipo de prova digital']==t),sum(not r['_mer'] for r in R if r['Tipo de prova digital']==t)] for t in S['tipo'] if S['tipo'][t]['n']>=5]
S['tipo_exame_p']=chi2_contingency(ex)[1];S['tipo_exame_V']=association(np.array(ex),method='cramer')
tb=[[v['k'],v['m']-v['k']] for t,v in S['tipo'].items() if t!='Não especificado na ementa' and v['m']>0]
S['tipo_nul_p']=chi2_contingency(tb)[1]
ne=S['tipo']['Não especificado na ementa'];oth_m=M-ne['m'];oth_k=N-ne['k'];S['ne_vs_p']=fisher_exact([[ne['k'],ne['m']-ne['k']],[oth_k,oth_m-oth_k]])[1]
S['ob']=dict(C.Counter(r['Mérito apreciado?'] for r in R if not r['_mer']))
kw=C.Counter()
for r in R:
    for k in (r.get('Palavras-chave') or '').split(';'): kw[k.strip()]+=1
S['kw']=dict(kw);S['tipo_ne']=sum(r['Tipo de prova digital']=='Não especificado na ementa' for r in R);S['etapa_gen']=sum(r['Etapa art. 158-B CPP']=='Genérica / não especificada' for r in R)
S['nul_kw']=sum(1 for r in R if r['_nul'] and 'nenhum indicador' not in (r['Palavras-chave'] or ''))
org=C.Counter(r['Órgão julgador'] for r in R);S['org']={o:dict(n=org[o],m=sum(r['_mer'] for r in R if r['Órgão julgador']==o),k=sum(r['_nul'] for r in R if r['Órgão julgador']==o),ks=sum(r['_n1'] for r in R if r['Órgão julgador']==o)) for o in org}
t5=[r for r in R if r['Órgão julgador'].startswith('T5') and r['_mer']];t6=[r for r in R if r['Órgão julgador'].startswith('T6') and r['_mer']]
def cmp(a,b,key='_nul'):
    x=sum(r[key] for r in a);y=sum(r[key] for r in b)
    f=fisher_exact([[x,len(a)-x],[y,len(b)-y]]);o=odds_ratio([[x,len(a)-x],[y,len(b)-y]]);ci=o.confidence_interval()
    p1,p2=x/len(a),y/len(b);se=math.sqrt(p1*(1-p1)/len(a)+p2*(1-p2)/len(b))
    return dict(x=x,na=len(a),y=y,nb=len(b),pa=pct(x,len(a)),pb=pct(y,len(b)),cia=cp(x,len(a)),cib=cp(y,len(b)),p=f[1],OR=o.statistic,orlo=ci.low,orhi=ci.high,dif=round(100*(p1-p2),1),dlo=round(100*(p1-p2-1.96*se),1),dhi=round(100*(p1-p2+1.96*se),1))
S['turma']=cmp(t5,t6);S['turma_s']=cmp(t5,t6,'_n1')
rel=lambda r:re.sub(r'^(Ministr[oa]|Min\.)\s+','',r['Relator(a)'].split('(')[0]).replace('Rogerio Schietti Cruz','Rogerio Schietti').strip().title().replace(' Da ',' da ').replace(' De ',' de ')
x=[r for r in t5 if rel(r) not in ('Ribeiro Dantas','Joel Ilan Paciornik')];S['sem2']=cmp(x,t6)
x=[r for r in t5 if rel(r)!='Ribeiro Dantas'];S['semRD']=cmp(x,t6)
S['rel']={}
for r in t5+t6:
    k=rel(r);d=S['rel'].setdefault(k,dict(t=r['Órgão julgador'][:2],m=0,k=0,ks=0));d['m']+=1;d['k']+=r['_nul'];d['ks']+=r['_n1']
# heterogeneity among relators within T5 (Monte Carlo exact-like permutation of chi2)
def perm_het(rows,B=20000,seed=1):
    labs=[rel(r) for r in rows];y=np.array([r['_nul'] for r in rows],int);g=sorted(set(labs));idx=np.array([g.index(l) for l in labs])
    def stat(yy):
        t=0
        for j in range(len(g)):
            m=idx==j;nj=m.sum();o=yy[m].sum();e=nj*yy.mean()
            t+=(o-e)**2/e+((nj-o)-(nj-e))**2/(nj-e)
        return t
    s0=stat(y);rng=np.random.default_rng(seed);c=0
    for _ in range(B):
        if stat(rng.permutation(y))>=s0-1e-12:c+=1
    return (c+1)/(B+1)
S['het_t5']=perm_het(t5);S['het_t6']=perm_het(t6)
# sensitivity hybrids
t5b=t5+[r for r in R if r['Órgão julgador'].startswith('T5') and r['_hib'] and not r['_mer']];t6b=t6+[r for r in R if r['Órgão julgador'].startswith('T6') and r['_hib'] and not r['_mer']]
S['sens']=cmp(t5b,t6b);S['hib']=sum(r['_hib'] for r in R);S['hib_na']=sum(1 for r in R if r['_hib'] and not r['_mer'])
# MH by tipo
grp=lambda t:{'Não especificado na ementa':'ne','Extração forense de dispositivo':'ext','Mensagens de aplicativo (WhatsApp, Telegram etc.)':'msg','Imagens / fotografias':'img','Vídeo':'vid'}.get(t,'out')
St=C.defaultdict(lambda:[0,0,0,0])
for r in t5: St[grp(r['Tipo de prova digital'])][0 if r['_nul'] else 1]+=1
for r in t6: St[grp(r['Tipo de prova digital'])][2 if r['_nul'] else 3]+=1
num=den=A=EA=VA=0
for a,b,c,d in St.values():
    nn=a+b+c+d
    if nn<2: continue
    num+=a*d/nn;den+=b*c/nn;r1,r2,c1,c2=a+b,c+d,a+c,b+d;A+=a;EA+=r1*c1/nn;VA+=r1*r2*c1*c2/(nn*nn*(nn-1))
st=(abs(A-EA)-0.5)**2/VA;S['mh']=dict(OR=num/den,p=chi2.sf(st,1))
rej=[r for r in R if r['_mer'] and not r['_nul']]
S['rej_prej']=sum(r['Fundamento principal'].startswith('Ausência de prejuízo') for r in rej);S['rej_aut']=sum(r['Provas autônomas?']=='Sim' for r in rej)
pre=lambda r:any(p in (r.get('Jurisprudência / súmulas citadas') or '') for p in ['143.169','828.054','2.967.413'])
S['par_n']=sum(pre(r) for r in R if r['_nul']);S['par_r']=sum(pre(r) for r in rej)
def nz(s): return unicodedata.normalize('NFKD',(s or '').lower()).encode('ascii','ignore').decode()
T=lambda r:nz(r.get('Fundamentação (síntese)'))+' || '+nz(r.get('Tese de julgamento / ratio'))
D={'adult':r'adultera|manipula|contamina|comprometimento','prej':r'prejuizo|563|nullite','auton':None,'obice':r'sumula 7|via estreita|revolvimento|reexame|dilacao probatoria','docok':r'hash|lacr|laudo|pericia oficial|ferramenta forense|relatorio tecnico|formulario','juizo':r'confirmad|ratificad|contraditorio|confess|confissao|admitiu|reconheceu o envio','autjud':r'autorizacao judicial|autorizad[ao] judicialmente|mandado','generic':r'generic|abstrat|mera alegacao','partic':r'particular|interlocutor|pela vitima|pela propria vitima|espontaneamente','perito':r'158-c|preferencial|perito oficial|investigador','preclu':r'preclus|algibeira|arguicao tardia|alegacao tardia|tardiamente','tempus':r'tempus regit|irretroa|anterior(es)? a lei 13\.964|antes da lei 13\.964'}
S['mot']={}
for k,p in D.items():
    if k=='auton': S['mot'][k]=sum(1 for r in rej if r['Provas autônomas?']=='Sim' or re.search(r'autonom|independente|conjunto probatorio|outros elementos|demais provas|corrobora',T(r)))
    else: S['mot'][k]=sum(1 for r in rej if re.search(p,T(r)))
ob=[r for r in R if r['Mérito apreciado?']=='Não - outro óbice processual' and not r['_mer']]
OO={'dilacao':r'dilacao|via estreita|revolvimento|exame aprofundado|reexame','182':r'182|dialeticidade|impugnacao especifica|impugnar especificamente','reitera':r'reitera','substitutivo':r'substitutiv|sucedaneo','liminar':r'691|liminar','s28x':r'sumula 28[34]|283/stf|284/stf','revisao':r'revisao criminal|transito em julgado','instrucao':r'instrucao'}
S['ob_outro_n']=len(ob);S['ob_outro']={k:sum(1 for r in ob if re.search(p,T(r))) for k,p in OO.items()}
# Holm on secondary tests
sec={'semRD':S['semRD']['p'],'sem2':S['sem2']['p'],'sens':S['sens']['p'],'mh':S['mh']['p'],'turma_s':S['turma_s']['p'],'het_t5':S['het_t5'],'tipo_nul':S['tipo_nul_p'],'uf_het':S['uf_het_p']}
items=sorted(sec.items(),key=lambda x:x[1]);m=len(items);adj={};run=0
for i,(k,p) in enumerate(items): run=max(run,min(1,(m-i)*p));adj[k]=run
S['holm']=adj
json.dump(R,open(RES/'03_corpus_807.json','w',encoding='utf-8'),ensure_ascii=False);json.dump(S,open(RES/'03_estatisticas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1,default=float)
print('processos recursais:', S['n'], '| mérito apreciado:', S['M'], '| vício reconhecido:', S['N'], '| nível 1:', S['Ns'])

# Planilha simplificada da base (uma linha por processo recursal)
import csv
COLS = [('processo', 'Processo'), ('n_registro', 'Nº registro'), ('regiao', '_reg'), ('uf', '_uf'), ('orgao_julgador', 'Órgão julgador'),
        ('relator', 'Relator(a)'), ('data_julgamento', 'Data julgamento'), ('data_publicacao', 'Data publicação'),
        ('tipo_prova', 'Tipo de prova digital'), ('etapa_158B', 'Etapa art. 158-B CPP'), ('merito_campo', 'Mérito apreciado?'),
        ('fundamento_principal', 'Fundamento principal'), ('provas_autonomas', 'Provas autônomas?'),
        ('merito_apreciado', '_mer'), ('vicio_reconhecido', '_nul'), ('nivel1', '_n1'), ('nivel2', '_n2'), ('hibrido', '_hib')]
with open(RES / '03_corpus_807.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh, delimiter=';'); w.writerow([c for c, _ in COLS])
    for r in R: w.writerow([int(r.get(k, False)) if k.startswith('_') and k not in ('_reg', '_uf') else r.get(k, '') for _, k in COLS])
