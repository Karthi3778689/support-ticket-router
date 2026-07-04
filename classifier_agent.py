"""
Classifier Agent
-----------------
Responsibility: Read the raw support ticket text and determine which
category it belongs to. Uses a keyword-scoring approach: each category
has a set of associated keywords, and the category with the highest
keyword match count wins.

This is the "intake" agent - the first agent in the pipeline that all
other agents depend on.
"""


class ClassifierAgent:
    name = "Classifier Agent"

    CATEGORY_KEYWORDS = {
        "Billing": [
            "invoice", "payment", "charge", "charged", "refund", "subscription",
            "billing", "price", "cost", "credit card", "renew", "renewal",
            "overcharged", "receipt", "plan upgrade", "downgrade"
        ],
        "Technical": [
            "error", "bug", "crash", "not working", "broken", "fails", "failed",
            "loading", "login", "log in", "password", "reset", "install",
            "installation", "update", "app", "website", "server", "down",
            "slow", "freeze", "freezing", "404", "500"
        ],
        "Account": [
            "account", "profile", "delete my account", "username", "email change",
            "verify", "verification", "suspended", "banned", "locked out",
            "two-factor", "2fa", "signup", "sign up", "registration"
        ],
        "General": [
            "question", "how do i", "how to", "information", "feedback",
            "suggestion", "feature request", "thank you", "help"
        ],
    }

    def run(self, ticket_text: str) -> dict:
        text = ticket_text.lower()
        scores = {}

        for category, keywords in self.CATEGORY_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in text)
            scores[category] = score

        # Pick the category with the highest score; default to General
        best_category = max(scores, key=scores.get)
        if scores[best_category] == 0:
            best_category = "General"

        return {
            "agent": self.name,
            "category": best_category,
            "confidence_scores": scores,
        }
