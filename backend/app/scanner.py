import re

def detect_vulnerabilities(smart_contract_code: str):
    vulnerabilities = []

    # Reentrancy
    if re.search(r'\.call\{|\.send\(', smart_contract_code, re.IGNORECASE):
        vulnerabilities.append({
            "type": "Reentrancy Attack",
            "severity": "Critical",
            "recommendation": "Use checks-effects-interactions pattern or ReentrancyGuard."
        })

    # Integer overflow (for older Solidity)
    if not re.search(r'pragma solidity\s+\^?0\.8', smart_contract_code):
        vulnerabilities.append({
            "type": "Integer Overflow / Underflow",
            "severity": "High",
            "recommendation": "Upgrade to Solidity ^0.8.x or use SafeMath."
        })

    # Hardcoded secrets
    if re.search(r'"[a-zA-Z0-9]{32,}"', smart_contract_code):
        vulnerabilities.append({
            "type": "Hardcoded Secrets",
            "severity": "High",
            "recommendation": "Never hardcode secrets or private keys."
        })

    # Access control
    if re.search(r'function\s+\w+\s*\(', smart_contract_code) and not re.search(r'onlyOwner|AccessControl', smart_contract_code):
        vulnerabilities.append({
            "type": "Access Control Issue",
            "severity": "Medium",
            "recommendation": "Restrict sensitive functions using access control modifiers."
        })

    return vulnerabilities
