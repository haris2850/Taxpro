from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Backend Running"
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

@app.post("/invoice")
def invoice(data: dict):

    print(data)

    return {

        "status": "received",

        "invoice_no": "INV-1001"

    }