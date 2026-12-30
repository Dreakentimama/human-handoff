"""Decide whether a message can go to a bot or needs a person."""
import re

def route(message, rules, failed_tries=0):
    """Return {to, priority, reasons}. Lower priority number is more urgent."""
    hits = [r for r in rules if re.search(r["pattern"], message, re.I)]
    reasons = [r["reason"] for r in hits]
    priority = min((r["priority"] for r in hits), default=9)
    if failed_tries >= 2:
        reasons.append("bot already failed twice")
        priority = min(priority, 2)
    return {"to": "person" if reasons else "bot", "priority": priority, "reasons": reasons}

def queue(messages, rules):
    routed = [{**m, **route(m["text"], rules, m.get("failed_tries", 0))} for m in messages]
    return sorted(routed, key=lambda m: m["priority"])
