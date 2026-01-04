from rules import STANDARDS

def run_all_checks(parsed, standard="ieee"):
    rules = STANDARDS[standard]

    formatting_score = 100
    structure_score = 100
    reference_score = 100
    issues = []

    # ---------- STRUCTURE ----------
    for sec in rules["required_sections"]:
        if sec not in parsed["sections"]:
            structure_score -= 15
            issues.append(
                f"Missing required section ({rules['name']}): {sec}"
            )

    # ---------- FORMATTING ----------
    if parsed["pages"] > rules["max_pages"]:
        formatting_score -= 30
        issues.append(
            f"Page limit exceeds {rules['name']} maximum ({rules['max_pages']})"
        )

    # ---------- REFERENCES ----------
    if len(parsed["references"]) == 0:
        reference_score -= 40
        issues.append(
            f"No {rules['name']} style references detected"
        )

    formatting_score = max(formatting_score, 0)
    structure_score = max(structure_score, 0)
    reference_score = max(reference_score, 0)

    overall = round(
        (formatting_score + structure_score + reference_score) / 3
    )

    return {
        "standard": rules["name"],
        "scores": {
            "overall": overall,
            "formatting": formatting_score,
            "structure": structure_score,
            "references": reference_score
        },
        "issues": issues
    }
