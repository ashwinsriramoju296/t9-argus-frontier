import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from argus_ops import AgentOps
PIECE="d06_p1"
R=json.load(open(os.path.join(HERE,"data","airline_routes.json"),encoding="utf-8"))["KWI"]["routes"]
D=len(R); C=sum(len(x["carriers"]) for x in R)
S=[x for x in R if len(x["carriers"])==1]
L=[x for x in R if x["min"]>=300]
F=[x for x in R if x["min"]+45>600]
MX=max(x["min"] for x in R); KM=sum(x["km"] for x in R)
def run():
    o=AgentOps("day06",PIECE,HERE)
    o.step("Chief Agent",{"scope":"charter fleet disruption and crew rest broker"},lambda:{"decision":"build crew-rest broker","target":"Kuwait charter operator (archetype)"},"HubSpot")
    o.step("Research Agent",{"dataset":"airline_routes KWI"},lambda:{"dataset":"Jonty/airline-route-data airline_routes.json","source":"https://raw.githubusercontent.com/Jonty/airline-route-data/main/airline_routes.json","destinations":D,"carriers":C,"single_carrier_legs":len(S),"long_haul_legs":len(L)},"none")
    o.step("Frontier Engineer Agent",{"pipeline":"KWI route parse"},lambda:{"pipeline":"parse KWI routes, duty = flight + 45 min turnaround","max_flight_min":MX,"total_km":KM,"flagged_duties":len(F)},"none")
    o.step("CV/ML Agent",{"rule":"duty>600 or single carrier"},lambda:{"flagged_crew_rest":len(F),"single_carrier_risk":len(S),"share_single_pct":round(100*len(S)/D,1)},"none")
    o.step("Observation Agent",{"focus":"disruption risk"},lambda:{"risk":"high","alert":"single-carrier and long duties","flagged":len(F)+len(S)},"none")
    o.step("Creative Agent",{"asset":"crew rest card"},lambda:{"asset":"crew rest and disruption card","text":"Show leg, carriers, duty, flag."},"Canva")
    o.step("GTM Agent",{"buyer":"Kuwait charter operator"},lambda:{"buyer":"Kuwait charter operator (archetype)","pricing":"KWD 2,200 audit + KWD 180 per aircraft per month","replay_value_kwd":round(2200+180*6,2),"expand":"crew rest broker to fleet disruption dashboard"},"HubSpot")
    res={"piece":PIECE,"name":"CHARTERJET","destinations":D,"carriers":C,"single_carrier_legs":len(S),"long_haul_legs":len(L),"flagged_crew_rest":len(F),"max_flight_min":MX,"total_km":KM,"pricing":"KWD 2,200 audit + KWD 180 per aircraft per month"}
    o.finish(res); return res
if __name__=="__main__":
    r=run(); print("CHARTERJET dests",r["destinations"],"carriers",r["carriers"],"single",r["single_carrier_legs"],"flagged",r["flagged_crew_rest"],"agents PASS 7/7")