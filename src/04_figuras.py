"""Etapa 4: Figuras 1 e 2 do artigo."""
from comum import RES
import json,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import beta
S=json.load(open(RES/'03_estatisticas.json',encoding='utf-8'))
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif','Liberation Serif'],'font.size':8})
# Figura 1: destino da alegação por Turma
fig,a=plt.subplots(figsize=(3.3,1.75))
o5=S['org']['T5 - Quinta Turma'];o6=S['org']['T6 - Sexta Turma']
tot=[o6['n'],o5['n']];na=[o6['n']-o6['m'],o5['n']-o5['m']];rj=[o6['m']-o6['k'],o5['m']-o5['k']];nu=[o6['k'],o5['k']]
p=lambda v:[100*x/t for x,t in zip(v,tot)];y=[0,1]
a.barh(y,p(na),color='#d9d9d9',edgecolor='k',lw=.6,label='Não apreciada (óbice)')
a.barh(y,p(rj),left=p(na),color='#7f7f7f',edgecolor='k',lw=.6,label='Rejeitada no mérito')
a.barh(y,p(nu),left=[x+z for x,z in zip(p(na),p(rj))],color='k',edgecolor='k',lw=.6,label='Vício reconhecido (níveis 1 e 2)')
a.set_yticks(y,[f"Sexta Turma\n(n = {tot[0]})",f"Quinta Turma\n(n = {tot[1]})"]);a.set_xlim(0,100);a.set_xlabel('% dos processos',fontsize=7)
a.legend(fontsize=6.3,ncol=2,loc='upper center',bbox_to_anchor=(.32,-.42),frameon=False,handlelength=1.2,columnspacing=.8)
a.tick_params(direction='in',top=True,right=True,labelsize=6.8)
fig.tight_layout();fig.savefig(RES/'figura1.png',dpi=400,bbox_inches='tight',pad_inches=0.03);plt.close(fig)
# Figura 2: taxa por relator
fig,b=plt.subplots(figsize=(3.3,3.0))
rel=sorted(S['rel'].items(),key=lambda kv:(kv[1]['t'],kv[1]['k']/kv[1]['m']))
short={"Ribeiro Dantas":"Ribeiro Dantas","Joel Ilan Paciornik":"Paciornik","Maria Marluce Caldas":"Marluce Caldas","Reynaldo Soares da Fonseca":"Reynaldo Soares","Messod Azulay Neto":"Messod Azulay","Nilsoni de Freitas":"Nilsoni de Freitas","Rogerio Schietti":"Schietti","Sebastião Reis Júnior":"Sebastião Reis","Carlos Pires Brandão":"Pires Brandão","Og Fernandes":"Og Fernandes","Antonio Saldanha Palheiro":"Saldanha Palheiro"}
labs=[];rates=[];lo=[];hi=[];cols=[]
for k,v in rel:
    n,m=v['k'],v['m'];r=100*n/m;l=0 if n==0 else 100*beta.ppf(.025,n,m-n+1);h=100*beta.ppf(.975,n+1,m-n)
    labs.append(f"{short[k]} ({n}/{m})");rates.append(r);lo.append(r-l);hi.append(h-r);cols.append('#7f7f7f' if v['t']=='T5' else 'white')
yy=list(range(len(rel)))
b.barh(yy,rates,color=cols,edgecolor='k',lw=.6,height=.6)
b.errorbar(rates,yy,xerr=[lo,hi],fmt='none',ecolor='k',capsize=2,lw=.7)
b.set_yticks(yy,labs,fontsize=6.5);b.set_xlim(0,45);b.set_xlabel('Reconhecimento / mérito apreciado (%)',fontsize=7)
b.axhline(4.5,color='k',lw=.5,ls='--')
b.text(43,0.0,'Quinta Turma',ha='right',va='center',fontsize=6.5,style='italic');b.text(43,10.0,'Sexta Turma',ha='right',va='center',fontsize=6.5,style='italic')
b.tick_params(direction='in',top=True,right=True,labelsize=6.8)
fig.tight_layout();fig.savefig(RES/'figura2.png',dpi=400,bbox_inches='tight',pad_inches=0.03)
print('figuras gravadas em resultados/')
