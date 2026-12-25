import httpx
from tools2 import *
from user_api import *
from config import gemini_client


class Agent():

    def __init__(self,system_prompt,tools,history):
        self.system_prompt = {'parts': [{'text': system_prompt}]}
        self.tools = tools   # This are dict of tools gemini only need schema for each tool
        self.history = history

    def run(self,user_text):

        du = {'role':'user','parts':[{'text':user_text}]}
        self.history.append(du)

        while True:

            tools_schema = [tool['schema'] for tool in self.tools.values()]

            payload = {
                'tools': [{"function_declarations": tools_schema}],
                'contents': self.history,
                'systemInstruction': self.system_prompt
            }

            response = call_api(gemini_client,'POST','/models/gemini-3.5-flash-lite:generateContent',json=payload)

            if not response['ok']:
                print(f"Something went wrong: {response}")
                self.history.pop()
                break

            data = response['data']
            parts = data['candidates'][0]['content']['parts']

            tool_responses = []

            for i in parts:

                if i.get('text'):
                    ai_text = i.get('text')
                    print(f"Gemini: {ai_text}\n")

                elif i.get('functionCall'):
                    call = i.get('functionCall')
                    name = call.get('name')
                    args = call.get('args')

                    if name not in self.tools:
                        d = {
                            "functionResponse": {
                            "name": name,
                            "response": {'error':f'The tool {name} does not exist'}
                                }
                            }
                        tool_responses.append(d)

                    else:

                        try:

                            fucntion = self.tools[name]['function']
                            result = fucntion(**args)

                            if not isinstance(result, dict):
                                result = {"result": result}  # In case if some tools are returning list or other dt

                            d = {
                                "functionResponse": {
                                    "name":name,
                                    "response": result
                                }
                            }

                            tool_responses.append(d)

                        except Exception as e:
                                d = {
                                "functionResponse": {
                                "name": name,
                                "response": {'error':f"This error occured {e}"}
                                    }
                                }
                                tool_responses.append(d)


            dm = {'role':'model','parts':parts}
            self.history.append(dm)   

            if tool_responses:
                self.history.append({'role':'user','parts':tool_responses})
                continue    
            else:     
                break


admin_agent = Agent("This is the admin in an ecommerce store answer to the point short",ADMIN_TOOLS,[])
user_agent = Agent("This is the user in an ecommmerice store answer in 3-4 lines",CUSTOMER_TOOLS,[])
# rider_agent = Agent()



# while True:

#     u = input("You: ")

#     if u == 'q':
#         break

#     user_agent.run(u)




# The show order method print instead of returning need to redirect ai to use another method
