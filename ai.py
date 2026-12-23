import httpx
from tools import *


class Agent():

    def __init__(self,system_prompt,tools):
        self.system_prompt = system_prompt
        self.tools = tools   # This are dict of tools gemini only need schema for each tool
        self.history = []

    def run(self):
        pass


admin_agent = Agent()
user_agent = Agent()
rider_agent = Agent()



