"""Datos SINTÉTICOS de una firma jurídica ficticia (penal y familia). No contiene casos ni clientes reales. Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(606); n=3200
src=rng.choice(["Referido","Google (búsqueda)","Meta Ads","Directorio web","Redes orgánicas"],n,p=[.18,.24,.34,.12,.12])
area=rng.choice(["Penal","Familia"],n,p=[.42,.58])
date=pd.to_datetime("2025-01-01")+pd.to_timedelta(rng.integers(0,365,n),unit="D")
# probabilidad de agendar consulta y de contratar según canal y área (supuestos declarados en el README)
p_cons={"Referido":.78,"Google (búsqueda)":.55,"Meta Ads":.34,"Directorio web":.42,"Redes orgánicas":.40}
p_ret ={"Referido":.62,"Google (búsqueda)":.48,"Meta Ads":.30,"Directorio web":.35,"Redes orgánicas":.33}
cons=np.array([rng.random()<p_cons[s] for s in src])
ret=np.array([c and rng.random()<p_ret[s]*(1.12 if a=="Penal" else .95) for c,s,a in zip(cons,src,area)])
resp=np.where(np.isin(src,["Meta Ads","Redes orgánicas"]),rng.gamma(2.2,70,n),rng.gamma(2.0,25,n)).round(0)
ret=np.where((resp>240)&ret,rng.random(n)>.45,ret)
fee=np.where(ret,np.where(area=="Penal",rng.normal(6.8,1.6,n),rng.normal(3.6,.9,n)).clip(1.2,None)*1e6,0).round(-3)
cost={"Referido":0,"Google (búsqueda)":38000,"Meta Ads":24000,"Directorio web":30000,"Redes orgánicas":0}
cpl=np.array([cost[s]*rng.uniform(.8,1.2) for s in src]).round(0)
pd.DataFrame(dict(fecha=date,canal=src,area=area,tiempo_respuesta_min=resp,agendo_consulta=cons.astype(int),contrato=ret.astype(int),honorarios_cop=fee,costo_lead_cop=cpl)).sort_values("fecha").to_csv("data/leads.csv",index=False)
