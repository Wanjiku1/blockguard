from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from app.scanner import detect_vulnerabilities

app = FastAPI(
    title="BlockGuard API",
    description="AI-powered smart contract security",
    version="1.0.0"
)

# In-memory free scan tracking (MVP)
scan_tracker = {}

class ContractInput(BaseModel):
    code: str

@app.get("/")
def root():
    return {"name": "BlockGuard", "status": "running"}

@app.post("/scan")
def scan_contract(contract: ContractInput, request: Request):
    ip = request.client.host

    if scan_tracker.get(ip, 0) >= 1:
        raise HTTPException(
            status_code=403,
            detail="Free scan limit reached. Upgrade to BlockGuard Pro."
        )

    issues = detect_vulnerabilities(contract.code)
    scan_tracker[ip] = scan_tracker.get(ip, 0) + 1

    risk_score = min(100, len(issues) * 25)

    severity = "Low"
    if risk_score >= 70:
        severity = "High"
    elif risk_score >= 40:
        severity = "Medium"

    return {
        "product": "BlockGuard",
        "risk_score": risk_score,
        "severity": severity,
        "issues": issues,
        "summary": f"{len(issues)} vulnerabilities detected"
    }
