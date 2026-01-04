def generate_report(results):
    return {
        "standard": results["standard"],
        "compliance_score": results["scores"]["overall"],
        "breakdown": results["scores"],
        "issues": results["issues"]
    }
