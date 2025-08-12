import os
from typing import List, Dict
def run_restock_simulation(items: List[Dict]):
    if not os.getenv("CREWAI_REAL"):
        recs=[]
        for it in items:
            deficit=max(0, it['safety_stock']+it['forecast_next_30d']-it['on_hand'])
            recs.append({"sku":it['sku'],"location":it['location'],
                         "recommended_order_qty":deficit,
                         "rationale":"Cover safety + 30d forecast minus on-hand."})
        return recs,"CrewAI mocked unless CREWAI_REAL=1"
    return [],"CrewAI real mode not implemented"
