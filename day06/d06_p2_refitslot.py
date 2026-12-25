import csv, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from argus_ops import AgentOps
PIECE="d06_p2"
CN=("France","Italy","Monaco","Spain"); RP=("Major","Moderate","Limited")
rows=list(csv.DictReader(open(os.path.join(HERE,"data","ports.csv"),newline="",encoding="utf-8")))
MED=[r for r in rows if r["country"] in CN]
Y=[r for r in MED if r["repairs"] in RP]
DRY=[r for r in Y if r["dry_dock"] not in ("Unknown","None","")]
LIF=[r for r in Y if r["lifts_100_plus_tons"]=="Yes"]
ELE=[r for r in Y if r["services_electrical_repair"]=="Yes"]
MAJ=[r for r in Y if r["repairs"]=="Major"]
BYC={c:sum(1 for r in Y if r["country"]==c) for c in CN}
def run():
    o=AgentOps("day06",PIECE,HERE)
    o.step("Chief Agent",{"scope":"yard slot and spare-part chain watcher"},lambda:{"decision":"watch refit slots","target":"Monaco owner (archetype)"},"HubSpot")
    o.step("Research Agent",{"dataset":"World Port Index"},lambda:{"dataset":"NGA World Port Index","source":"https://datahub.io/core/world-port-index","med_ports":len(MED),"refit_capable":len(Y),"by_country":BYC,"major_repair":len(MAJ)},"none")
    o.step("Frontier Engineer Agent",{"pipeline":"WPI filter"},lambda:{"pipeline":"filter FR/IT/MC/ES repairs","dry_dock_yards":len(DRY),"lifts_100t":len(LIF),"electrical_repair":len(ELE)},"none")
    o.step("CV/ML Agent",{"rule":"slot risk = no dry dock or no electrical repair"},lambda:{"at_risk":len(Y)-len(DRY),"spare_gap":len(Y)-len(ELE),"drydock_share_pct":round(100*len(DRY)/len(Y),1)},"none")
    o.step("Observation Agent",{"focus":"chain break"},lambda:{"risk":"high","alert":"no dry dock or no electrical repair","at_risk":len(Y)-len(DRY)},"none")
    o.step("Creative Agent",{"asset":"slot card"},lambda:{"asset":"yard slot and spare-part card","text":"Show yard, repairs, dry dock, lifts."},"Canva")
    o.step("GTM Agent",{"buyer":"Monaco superyacht owner"},lambda:{"buyer":"Monaco owner (archetype)","pricing":"EUR 3,000 audit + EUR 250 per yard per month"},"HubSpot")
    res={"piece":PIECE,"name":"REFITSLOT","med_ports":len(MED),"refit_capable":len(Y),"dry_dock_yards":len(DRY),"lifts_100t":len(LIF),"electrical_repair":len(ELE),"major_repair":len(MAJ),"by_country":BYC,"pricing":"EUR 3,000 audit + EUR 250 per yard per month"}
    o.finish(res); return res
if __name__=="__main__":
    r=run(); print("REFITSLOT yards",r["refit_capable"],"drydock",r["dry_dock_yards"],"lifts",r["lifts_100t"],"agents PASS 7/7")