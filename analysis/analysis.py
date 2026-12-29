"""Análisis: embudo lead→consulta→contrato por canal, área y velocidad de respuesta. Verificación cruzada pandas == SQL (sqlite)."""
import pandas as pd, numpy as np, json, sqlite3
d=pd.read_csv("data/leads.csv",parse_dates=["fecha"])
ch=d.groupby("canal").agg(leads=("contrato","size"),consultas=("agendo_consulta","sum"),contratos=("contrato","sum"),honorarios=("honorarios_cop","sum"),costo=("costo_lead_cop","sum")).reset_index()
ch["pct_consulta"]=ch.consultas/ch.leads; ch["pct_contrato"]=ch.contratos/ch.leads; ch["cac"]=np.where(ch.contratos>0,ch.costo/ch.contratos,np.nan); ch["honor_por_lead"]=ch.honorarios/ch.leads
ch=ch.sort_values("pct_contrato",ascending=False)
d["banda"]=pd.cut(d.tiempo_respuesta_min,[-1,60,240,1e9],labels=["≤ 1 h","1–4 h","> 4 h"])
rb=d.groupby("banda",observed=True).agg(leads=("contrato","size"),pct_contrato=("contrato","mean")).reset_index()
ar=d.groupby("area").agg(leads=("contrato","size"),contratos=("contrato","sum"),honorarios=("honorarios_cop","sum")).reset_index(); ar["ticket"]=ar.honorarios/ar.contratos
d["mes"]=d.fecha.dt.to_period("M").astype(str); mo=d.groupby("mes").agg(leads=("contrato","size"),contratos=("contrato","sum")).reset_index()
k=dict(leads=len(d),consultas=int(d.agendo_consulta.sum()),contratos=int(d.contrato.sum()),conv=float(d.contrato.mean()),honorarios=float(d.honorarios_cop.sum()),
 costo=float(d.costo_lead_cop.sum()),pct_resp_gt4=float((d.tiempo_respuesta_min>240).mean()),resp_med=float(d.tiempo_respuesta_min.median()))
# verificación SQL
con=sqlite3.connect(":memory:"); d.drop(columns=["banda"]).to_sql("leads",con,index=False)
q=pd.read_sql("select canal,count(*) leads,sum(contrato) contratos from leads group by canal order by canal",con)
p=ch.set_index("canal").loc[q.canal,["leads","contratos"]].reset_index()
assert (q.leads.values==p.leads.values).all() and (q.contratos.values==p.contratos.values).all(); print("SQL == pandas OK")
ch.to_csv("analysis/channel_summary.csv",index=False); rb.to_csv("analysis/response_band.csv",index=False); ar.to_csv("analysis/area_summary.csv",index=False); mo.to_csv("analysis/monthly.csv",index=False)
json.dump(k,open("analysis/kpis.json","w"),indent=1,ensure_ascii=False)
print(json.dumps(k,indent=1)); print(ch.round(3).to_string()); print(rb.round(3)); print(ar.round(0))
