
import re

DOMAIN_TERMS = {
    "user": ["user", "customer", "member", "client", "account"],
    "project": ["project", "task", "ticket", "workflow", "kanban"],
    "commerce": ["order", "cart", "payment", "invoice", "product"],
    "content": ["post", "article", "document", "file", "media"],
    "booking": ["booking", "reservation", "appointment", "calendar"],
    "analytics": ["report", "dashboard", "metric", "analytics"],
}

def _sentences(text):
    return [part.strip(" -") for part in re.split(r"[.!?\n]+", text) if part.strip()]

def _entities(text):
    lowered = text.lower()
    found = []
    for entity, terms in DOMAIN_TERMS.items():
        if any(term in lowered for term in terms):
            found.append(entity)
    return found or ["user", "workspace", "activity"]

def analyze_requirement(text):
    sentences = _sentences(text)
    entities = _entities(text)
    features = sentences[:6] or [text.strip()]
    risks = []
    lowered = text.lower()
    if "payment" in lowered or "invoice" in lowered:
        risks.append("Payment and billing flows require audit logs and idempotent callbacks.")
    if "admin" in lowered:
        risks.append("Administrative actions should be role gated and traceable.")
    if "real-time" in lowered or "chat" in lowered:
        risks.append("Real-time events need reconnect and delivery-state handling.")
    if not risks:
        risks.append("Clarify permissions, data retention, and integration boundaries before production.")

    return {
        "summary": sentences[0] if sentences else text.strip(),
        "actors": ["Visitor", "Authenticated User", "Admin"],
        "entities": entities,
        "functional_requirements": [
            f"Support {feature[0].lower() + feature[1:] if len(feature) > 1 else feature}"
            for feature in features
        ],
        "non_functional_requirements": [
            "Responsive web UI with clear empty, loading, success, and error states.",
            "REST API with request validation and predictable JSON responses.",
            "Persistent domain model ready for a relational database.",
            "Secure authentication and authorization extension points.",
        ],
        "risks": risks,
    }
