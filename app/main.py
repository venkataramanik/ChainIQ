from fastapi import FastAPI
from app.routes import suppliers, shipments, inventory

app = FastAPI(title="Supply Chain Control Copilot", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
app.include_router(shipments.router, prefix="/shipments", tags=["shipments"])
app.include_router(inventory.router, prefix="/inventory", tags=["inventory"])

# Mount Gradio UI at /ui
try:
    from app.ui import build_demo
    from gradio import mount_gradio_app
    demo = build_demo()
    app = mount_gradio_app(app, demo, path="/ui")
except Exception as e:
    print("Gradio UI not mounted:", e)
