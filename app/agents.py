from app.prompts import SYSTEM_PROMPT

class HealthcareAgent:
    def __init__(self, memory, retriever, logger=None):
        self.memory = memory
        self.retriever = retriever
        self.logger = logger

    def process_query(self, user_query):
        if self.logger:
            self.logger.info(f"Received user query: {user_query}")
        patient_context = self.memory.lookup(user_query)
        if self.logger:
            self.logger.info(f"Agent memory context: {patient_context}")
        sub_goals = self.decompose_query(user_query, patient_context)
        responses = []
        for goal in sub_goals:
            resp = self.retriever.retrieve(goal)
            responses.append(resp)
            if self.logger:
                self.logger.info(f"Retrieved for goal '{goal}': {resp}")
        return "\n".join(responses)

    def decompose_query(self, query, context):
        if context["Name"] != "Unknown":
            return [f"Book appointment for {context['Name']}", f"Summarize treatment for {context.get('Summary', 'no summary')}"]
        return [query]
