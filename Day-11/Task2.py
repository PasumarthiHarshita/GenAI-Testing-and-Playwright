class BaseTest():
    def __init__(self, test_id, test_name, test_execution, test_status):
        self.test_id = test_id
        self.test_name = test_name
        self.test_execution = test_execution
        self.test_status = test_status

    def response(self):
        print(f"\nTest ID: {self.test_id}")
        print(f"Test Name: {self.test_name}")
        print(f"Test Execution: {self.test_execution}")
        print(f"Test Status: {self.test_status}")

    def report(self):
        print(f"Generating report for Test ID: {self.test_id} - Test Name: {self.test_name}")
        print(f"Test Execution: {self.test_execution}")
        print(f"Test Status: {self.test_status}")

class ChatBot(BaseTest):
    def __init__(self, test_id, test_name, test_execution, test_status, bot_name):
        super().__init__(test_id, test_name, test_execution, test_status)
        self.bot_name = bot_name

    def response(self):
        super().response()
        print(f"Bot Name: {self.bot_name}\n")
    def report(self):
        super().report()
        print(f"Bot Name: {self.bot_name}\n")

class Rag(BaseTest):
    def __init__(self, test_id, test_name, test_execution, test_status, bot_name):
            super().__init__(test_id, test_name, test_execution, test_status)
            self.bot_name = bot_name
    
    def response(self):
        super().response()
        print(f"Bot Name: {self.bot_name}\n")
    def report(self):
        super().report()
        print(f"Bot Name: {self.bot_name}\n")

class Agent(BaseTest):
    def __init__(self, test_id, test_name, test_execution, test_status, bot_name):
             super().__init__(test_id, test_name, test_execution, test_status)
             self.bot_name = bot_name
     
    def response(self):
        super().response()
        print(f"Bot Name: {self.bot_name}\n")
    def report(self):
        super().report()
        print(f"Bot Name: {self.bot_name}\n")

chatbot_test = ChatBot(1, "ChatBot Test", "Executed", "Passed", "ChatGPT")
rag_test = Rag(2, "RAG Test", "Executed", "Passed", "RAGBot")
agent_test = Agent(3, "Agent Test", "Executed", "Passed", "AgentBot")
chatbot_test.response()
chatbot_test.report()
rag_test.response()
rag_test.report()
agent_test.response()
agent_test.report()