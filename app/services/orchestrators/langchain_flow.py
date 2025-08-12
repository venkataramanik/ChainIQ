import os
def supplier_risk_with_langchain(question: str, retrieved_chunks: list) -> dict:
    if not os.getenv("LANGCHAIN_REAL"):
        return {"risk_score":58,"top_risks":["Supplier financial stress","Congestion"],
                "recommended_actions":["Raise safety stock","Qualify backup vendor"],"confidence":0.73}
    return {"risk_score":60,"top_risks":["TBD"],"recommended_actions":["TBD"],"confidence":0.7}
