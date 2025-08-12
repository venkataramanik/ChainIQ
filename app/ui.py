import json, gradio as gr
from app.services import rag, llm_client
from app.services.agents.arcade_actions import send_email
from app.services.agents.crewai_team import run_restock_simulation

def supplier_risk_ui(supplier_name: str, question: str) -> str:
    chunks = rag.retrieve_chunks(question)
    prompt = rag.build_rag_prompt(question, chunks)
    _ = llm_client.generate(prompt, max_tokens=300)
    resp = {"supplier_name": supplier_name, "risk_score":62,
            "top_risks":["Port congestion","Quality incidents"],
            "recommended_actions":["Increase safety stock","Dual-source critical SKUs"],
            "sources":[{"type":"doc","title":c.get("title",""),"url":c.get("url","")} for c in chunks],
            "confidence":0.78,"note":"Mocked until MongoDB/Voyage configured"}
    return json.dumps(resp, indent=2)

def escalate_ui(shipment_id: str, carrier: str, eta: str) -> str:
    subject = f"SLA Breach – Shipment {shipment_id} ({carrier})"
    body = f"Shipment {shipment_id} late vs SLA. Expected: {eta}. Please confirm recovery in 4h."
    email_id = send_email("carrier@example.com", subject, body)
    resp = {"action_taken":"email_sent","email_id":email_id,
            "next_steps":"Carrier to confirm recovery plan in 4h",
            "note":"Arcade mocked unless ARCADE_API_KEY set"}
    return json.dumps(resp, indent=2)

def restock_ui(items_json: str) -> str:
    try:
        items = json.loads(items_json)
        recs, note = run_restock_simulation(items)
        return json.dumps({"recommendations":recs,"note":note}, indent=2)
    except Exception as e:
        return json.dumps({"error":str(e)}, indent=2)

def build_demo():
    with gr.Blocks(title="Supply Chain Control Copilot") as demo:
        gr.Markdown("# Supply Chain Control Copilot")
        with gr.Tab("Supplier Risk"):
            s = gr.Textbox(label="Supplier Name", value="Acme Parts")
            q = gr.Textbox(label="Risk Question", value="Any risks for Q3 deliveries?")
            out = gr.Code(label="Response (JSON)")
            gr.Button("Analyze Risk").click(supplier_risk_ui, [s,q], out)
        with gr.Tab("Shipment Escalation"):
            sid = gr.Textbox(label="Shipment ID", value="SHP-1001")
            car = gr.Textbox(label="Carrier", value="DHL")
            eta = gr.Textbox(label="Expected Arrival (YYYY-MM-DD)", value="2025-08-15")
            out2 = gr.Code(label="Response (JSON)")
            gr.Button("Send Escalation Email").click(escalate_ui, [sid,car,eta], out2)
        with gr.Tab("Inventory Restock"):
            items = gr.Textbox(label="Items JSON", value='[{"sku":"SKU-1","location":"ATL","on_hand":40,"safety_stock":60,"lead_time_days":14,"forecast_next_30d":80}]')
            out3 = gr.Code(label="Response (JSON)")
            gr.Button("Get Restock Recommendations").click(restock_ui, [items], out3)
    return demo
