"""
Priority Agent
---------------
Responsibility: Analyze the ticket text (and the category from the
Classifier Agent) to determine urgency. This demonstrates agent
hand-off: this agent's decision is influenced by the previous agent's
output, not just the raw text alone.
"""


class PriorityAgent:
    name = "Priority Agent"

    CRITICAL_WORDS = [
        "urgent", "asap", "immediately", "emergency", "critical",
        "down", "cannot access", "can't access", "lost all", "data loss",
        "security breach", "hacked", "unauthorized"
    ]
    HIGH_WORDS = [
        "not working", "broken", "failed", "error", "crash", "stuck",
        "overcharged", "double charged", "locked out"
    ]
    LOW_WORDS = [
        "question", "suggestion", "feedback", "feature request",
        "just wondering", "when you get a chance", "no rush"
    ]

    # Some categories carry inherent baseline urgency
    CATEGORY_BASELINE = {
        "Billing": "Medium",
        "Technical": "Medium",
        "Account": "Medium",
        "General": "Low",
    }

    def run(self, ticket_text: str, category: str) -> dict:
        text = ticket_text.lower()

        if any(word in text for word in self.CRITICAL_WORDS):
            priority = "Critical"
        elif any(word in text for word in self.HIGH_WORDS):
            priority = "High"
        elif any(word in text for word in self.LOW_WORDS):
            priority = "Low"
        else:
            priority = self.CATEGORY_BASELINE.get(category, "Medium")

        return {
            "agent": self.name,
            "priority": priority,
        }
