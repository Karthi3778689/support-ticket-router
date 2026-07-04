"""
Orchestrator
------------
The coordination layer of the agentic system. It does not analyze
tickets itself - it decides the execution order of specialist agents
and passes data between them.

Flow:
    Raw ticket text
        -> Classifier Agent   (determines category)
        -> Priority Agent     (uses text + category to determine urgency)
        -> Response Agent     (uses category + priority to draft a reply)
        -> Logger Agent       (uses all outputs to compile final record)
    -> Final structured report returned to Flask app

Note how each agent after the first depends on the previous agents'
outputs, not just the raw ticket text - this dependency chain is what
makes this a true multi-agent pipeline rather than independent parallel
calls.
"""

from agents.classifier_agent import ClassifierAgent
from agents.priority_agent import PriorityAgent
from agents.response_agent import ResponseAgent
from agents.logger_agent import LoggerAgent


class Orchestrator:
    def __init__(self):
        self.classifier_agent = ClassifierAgent()
        self.priority_agent = PriorityAgent()
        self.response_agent = ResponseAgent()
        self.logger_agent = LoggerAgent()

    def route_ticket(self, ticket_text: str) -> dict:
        if not ticket_text or not ticket_text.strip():
            return {"error": "No ticket text provided."}

        # Step 1: Classify the ticket
        classifier_result = self.classifier_agent.run(ticket_text)
        category = classifier_result["category"]

        # Step 2: Determine priority (depends on category from Step 1)
        priority_result = self.priority_agent.run(ticket_text, category)
        priority = priority_result["priority"]

        # Step 3: Draft a response (depends on Steps 1 and 2)
        response_result = self.response_agent.run(category, priority)

        # Step 4: Log the final ticket record (depends on all previous steps)
        logger_result = self.logger_agent.run(
            classifier_result, priority_result, response_result
        )

        return {
            "classifier": classifier_result,
            "priority": priority_result,
            "response": response_result,
            "log": logger_result,
        }
