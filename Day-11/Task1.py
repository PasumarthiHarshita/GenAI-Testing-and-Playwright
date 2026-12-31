class Tester():
    def __init__(self, id, name):
        self.id = id
        self.name = name
    def login(self):
        print(f"\nTester with ID: {self.id} and Name: {self.name} has logged in.")

class ManualTester(Tester):
    def __init__(self, id, name, test_case):
        super().__init__(id, name)
        self.test_case = test_case

    def execute_manual_test(self):
        print(f"Executing manual test for case: {self.test_case}\n")

class AutomationTester(Tester):
    def __init__(self, id, name, script):
        super().__init__(id, name)
        self.script = script

    def execute_automation_test(self):
        print(f"Executing automation test with script: {self.script}\n")

manual_tester = ManualTester(1, "John", "Login Test")
automation_tester = AutomationTester(2, "Jane", "Login Script")
manual_tester.login()
manual_tester.execute_manual_test()
automation_tester.login()
automation_tester.execute_automation_test()