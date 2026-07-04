"""
Logger Agent
-------------
Responsibility: Take the outputs of all previous agents (Classifier,
Priority, Response) and compile a final structured ticket record, as
if writing it to a support ticket system. This is the "final decision"
agent in the pipeline, similar to the Summarizer Agent pattern.
"""

from datetime import datetime


class LoggerAgent:
    name = "Logger Agent"

    def run(self, classifier_result: dict, priority_result: dict, response_result: dict) -> dict:
        category = classifier_result.get("category")
        priority = priority_result.get("priority")

        # Suggested routing team based on category
        team_map = {
            "Billing": "Billing & Payments Team",
            "Technical": "Technical Support Team",
            "Account": "Account Security Team",
            "General": "Customer Success Team",
        }
        assigned_team = team_map.get(category, "Customer Success Team")

        # Suggested SLA based on priority
        sla_map = {
            "Critical": "1 hour",
            "High": "4 hours",
            "Medium": "24 hours",
            "Low": "3 business days",
        }
        sla = sla_map.get(priority, "24 hours")

        return {
            "agent": self.name,
            "ticket_summary": {
                "category": category,
                "priority": priority,
                "assigned_team": assigned_team,
                "sla": sla,
                "logged_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        }
