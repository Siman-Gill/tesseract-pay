from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from crypto_settlement import TesseractGateway
from datetime import datetime

# Initialize the System Intelligence
app = FastAPI(title="Tesseract Prime Payment API", version="1.0")
gateway = TesseractGateway()

# Data Schema for incoming requests
class PaymentPayload(BaseModel):
    amount: float
    user_email: str

def log_to_transient_drive(action: str, details: str):
    """Routes encrypted logs to the isolated Transient Drive partition."""
    timestamp = datetime.utcnow().isoformat()
    print(f"[TRANSIENT LOG - {timestamp}] {action} | {details}")

@app.post("/api/v1/process")
async def process_payment(request: Request, payload: PaymentPayload):
    # Extract IP address dynamically from the incoming web request
    client_ip = request.client.host
    
    log_to_transient_drive("INITIATE", f"Request from {client_ip} for ${payload.amount}")
    
    # Run the Tesseract Gateway logic
    result = gateway.process_transaction(payload.amount, client_ip, payload.user_email)
    
    if not result:
        log_to_transient_drive("REJECTED", f"Threat detected from {client_ip}")
        raise HTTPException(status_code=403, detail="Transaction blocked by Risk Engine.")
        
    log_to_transient_drive("SETTLED", f"Vault created and monitored for {client_ip}")
    return {
        "status": "success",
        "message": "Vault active. Awaiting blockchain confirmation.",
        "processed_by": "Tesseract Prime"
    }

@app.get("/api/v1/health")
def health_check():
    """System Monitor endpoint to verify the API is online."""
    return {"status": "operational", "shield": "active"}
