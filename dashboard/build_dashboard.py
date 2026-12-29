"""Dashboard 06. Datos FICTICIOS (firma jurídica inventada). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); ch=pd.read_csv("analysis/channel_summary.csv").sort_values("pct_contrato"); rb=pd.read_csv("analysis/response_band.csv")
meta=ch[ch.canal=="Meta Ads"].iloc[0]; ref=ch[ch.canal=="Referido"].iloc[0]
sh_l=meta.leads/k["leads"]*100; sh_c=meta.contratos/k["contratos"]*100
fig,bg=new()
header(bg,"06 · Legal Intake & Case Pipeline","Meta Ads trae el 36% de los consultantes pero solo el 16% de los contratos",
 "Firma jurídica (ficticia) · penal y familia · 3.200 consultas de 2025 · datos sintéticos, ver README")
kpis(bg,[("Consultas recibidas",f"{k['leads']:,}".replace(",","."),f"{k['consultas']/k['leads']*100:.0f}% agenda una cita",BLUE),
 ("Contratación",f"{k['conv']*100:.1f}%",f"{k['contratos']} contratos de servicio",TEAL),
 ("Honorarios contratados",f"${k['honorarios']/1e6:,.0f} M".replace(",","."),"Penal: 60% de los honorarios",BLUE),
 ("Respuesta > 4 horas",f"{k['pct_resp_gt4']*100:.0f}%",f"contrata {rb.pct_contrato.iloc[2]*100:.1f}% vs {rb.pct_contrato.iloc[0]*100:.0f}% si ≤ 1 h",RED)])
ax=panel(fig,bg,60,370,1060,530,"Contratación por canal de origen (% de consultas)","Volumen de consultas a la derecha; el canal más grande no es el mejor",pad=(200,86,120,34))
ax.barh(ch.canal,ch.pct_contrato*100,color=[TEAL if v>.25 else (AMB if v>.15 else RED) for v in ch.pct_contrato],height=.58)
for i,(v,n) in enumerate(zip(ch.pct_contrato,ch.leads)):
    ax.text(v*100+.8,i,f"{v*100:.1f}%".replace(".",","),va="center",color=TXT,fontsize=13,fontweight="bold"); ax.text(62,i,f"{n:,}".replace(",","."),va="center",ha="right",color=DIM,fontsize=12)
ax.set_xlim(0,64); ax.set_xticks([]); ax.tick_params(labelsize=13,colors=TXT)
note(ax,(meta.pct_contrato*100+5,0),(19,0),f"Meta: {sh_l:.0f}% de consultas, {sh_c:.0f}% de contratos",RED)
ax=panel(fig,bg,1144,370,716,530,"Contratación según el tiempo de primera respuesta (%)","Responder rápido casi cuadruplica la contratación",pad=(34,86,30,70))
x=np.arange(3); ax.bar(x,rb.pct_contrato*100,color=[TEAL,AMB,RED],width=.55)
for i,v in enumerate(rb.pct_contrato*100): ax.text(i,v+.8,f"{v:.1f}%".replace(".",","),ha="center",color=TXT,fontsize=17,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels([f"{b}\nn = {n:,}".replace(",",".") for b,n in zip(rb.banda,rb.leads)]); ax.set_ylim(0,36); ax.set_yticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
strip(bg,"Qué haría",f"1) Redirigir parte del presupuesto de Meta (costo por contrato \\${meta.cac/1e3:.0f} mil) hacia Google (\\${ch[ch.canal=='Google (búsqueda)'].cac.iloc[0]/1e3:.0f} mil) y referidos.   2) Meta de respuesta ≤ 1 hora.")
footer(bg,"Datos sintéticos (data/generate_data.py, semilla fija); supuestos de conversión declarados en el README. Asociación, no causalidad.")
fig.savefig("dashboard/legal_pipeline_dashboard.png",dpi=100,facecolor=BG)
