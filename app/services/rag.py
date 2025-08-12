import os
from typing import List, Dict
MONGO_URI=os.getenv("MONGODB_URI"); VOYAGE_API_KEY=os.getenv("VOYAGE_API_KEY")
def retrieve_chunks(query: str) -> List[Dict]:
    if not (MONGO_URI and VOYAGE_API_KEY):
        return [
            {"text":"SLA requires 95% OTIF and max 48h delay.","title":"Acme SLA","url":"https://example.com/acme-sla"},
            {"text":"Port congestion impacting Asia-US lanes.","title":"Logistics News","url":"https://news.example.com/ports"}
        ]
    return []
def build_rag_prompt(question: str, chunks: List[Dict]) -> str:
    ctx="\n".join([f"- {c['title']}: {c['text']}" for c in chunks])
    return f"Use context to answer the supply chain risk question.\nContext:\n{ctx}\n\nQuestion: {question}\nReturn concise actions."
