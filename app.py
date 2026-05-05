from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "tickets.csv"
OUT = ROOT / "outputs"

KEYWORDS = {
    "billing": ["invoice", "refund", "charge", "payment", "price"],
    "tech": ["login", "error", "bug", "setup", "password"],
    "sales": ["demo", "quote", "plan", "upgrade", "pricing"],
    "spam": ["crypto", "winner", "free money", "guaranteed"],
}


def classify(text):
    lower = text.lower()
    scores = {label: sum(1 for word in words if word in lower) for label, words in KEYWORDS.items()}
    label, hits = max(scores.items(), key=lambda item: item[1])
    if hits == 0:
        label = "account"
    urgency = "high" if any(word in lower for word in ["urgent", "down", "locked", "chargeback"]) else "medium" if hits else "low"
    confidence = min(0.95, 0.45 + hits * 0.18)
    return label, urgency, round(confidence, 2)


def load_tickets():
    with DATA.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def main():
    OUT.mkdir(exist_ok=True)
    rows = []
    correct = 0
    for ticket in load_tickets():
        predicted, urgency, confidence = classify(ticket["subject"] + " " + ticket["body"])
        is_correct = predicted == ticket["true_category"]
        correct += int(is_correct)
        rows.append({**ticket, "predicted_category": predicted, "urgency": urgency, "confidence": confidence, "correct": is_correct})
    accuracy = round(correct / len(rows), 2)
    report = {"accuracy": accuracy, "total": len(rows), "category_counts": dict(Counter(row["predicted_category"] for row in rows)), "tickets": rows}
    (OUT / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    lines = [f"ticket routing accuracy: {accuracy}", "suggestions:"]
    lines.extend(f"- {row['id']} -> {row['predicted_category']} / {row['urgency']} ({row['confidence']})" for row in rows)
    (OUT / "example-output.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
