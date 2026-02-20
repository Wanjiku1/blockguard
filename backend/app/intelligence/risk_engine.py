def assess_risk(findings: list):
    """
    Converts technical vulnerabilities into business-level risk intelligence.
    """

    if not findings:
        return {
            "business_risk": "Low",
            "exploit_probability": "Low",
            "financial_impact": "Minimal",
            "recommended_action": "Safe to deploy"
        }

    high = [f for f in findings if f["severity"] == "HIGH"]
    medium = [f for f in findings if f["severity"] == "MEDIUM"]

    if high:
        return {
            "business_risk": "Critical",
            "exploit_probability": "High",
            "financial_impact": "Loss of funds, protocol compromise",
            "recommended_action": "DO NOT DEPLOY. Fix immediately."
        }

    if medium:
        return {
            "business_risk": "Moderate",
            "exploit_probability": "Medium",
            "financial_impact": "Partial loss, degraded trust",
            "recommended_action": "Fix issues before deployment"
        }

    return {
        "business_risk": "Low",
        "exploit_probability": "Low",
        "financial_impact": "Negligible",
        "recommended_action": "Safe to deploy"
    }
