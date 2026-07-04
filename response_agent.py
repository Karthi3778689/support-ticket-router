"""
Response Agent
---------------
Responsibility: Draft an appropriate customer-facing response template
based on the category (from Classifier Agent) and priority (from
Priority Agent). This agent depends on BOTH previous agents' outputs -
a clear demonstration of multi-agent coordination.
"""


class ResponseAgent:
    name = "Response Agent"

    TEMPLATES = {
        "Billing": (
            "Thank you for reaching out about your billing concern. "
            "We've forwarded this to our billing team, who will review "
            "your account and get back to you with a resolution."
        ),
        "Technical": (
            "Sorry for the trouble you're experiencing. Our technical "
            "team has been notified and will investigate the issue. "
            "In the meantime, please try clearing your cache or "
            "restarting the app."
        ),
        "Account": (
            "Thanks for contacting us about your account. For security "
            "purposes, our account specialists will verify your details "
            "and follow up shortly."
        ),
        "General": (
            "Thank you for your message! We appreciate you reaching out "
            "and will respond with the information you need shortly."
        ),
    }

    URGENCY_PREFIX = {
        "Critical": "🚨 This has been escalated to our priority queue. ",
        "High": "⚠️ We've flagged this as high priority. ",
        "Medium": "",
        "Low": "",
    }

    def run(self, category: str, priority: str) -> dict:
        base_message = self.TEMPLATES.get(category, self.TEMPLATES["General"])
        prefix = self.URGENCY_PREFIX.get(priority, "")

        draft = prefix + base_message

        return {
            "agent": self.name,
            "draft_response": draft,
        }
