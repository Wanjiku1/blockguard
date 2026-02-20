def analyze(code: str):
    findings = []

    if ".call(" in code:
        findings.append({
            "id": "SC-001",
            "title": "Reentrancy Vulnerability",
            "severity": "HIGH",
            "confidence": 0.85,
            "description": "External call before state update may allow reentrancy.",
            "recommendation": "Use Checks-Effects-Interactions pattern or ReentrancyGuard."
        })

    if "tx.origin" in code:
        findings.append({
            "id": "SC-002",
            "title": "Improper Authorization",
            "severity": "MEDIUM",
            "confidence": 0.75,
            "description": "tx.origin used for authorization is unsafe.",
            "recommendation": "Use msg.sender instead."
        })

    return findings
