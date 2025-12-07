AGENT_REGISTRY = {}
import os
import json
from dotenv import load_dotenv
load_dotenv(override=True)
from openai import OpenAI
client = OpenAI()
api_key = os.getenv('OPENAI_API_KEY')

tools = [
    {
        "type": "function",
        "name": "get_horoscope",
        "description": "Get today's horoscope for an astrological sign.",
        "parameters": {
            "type": "object",
            "properties": {
                "sign": {
                    "type": "string",
                    "description": "An astrological sign like Taurus or Aquarius",
                },
            },
            "required": ["sign"],
        },
    },
]
Management_tools = [
    {
        "type": "function",
        "name": "SpawnAgent",
        "description": "Spawn an Agent/Worker.",
        "parameters": {
            "type": "object",
            "properties": {
                "role": {
                    "type": "string",
                    "description": "Their role to finish the job. Choose from :Worker, and Checker",
                },
                "name": {
                    "type": "string",
                    "description": "The agents name",
                }
            },
            "required": ["role","name"],
        },
    },
]
def SpawnAgent(role,name): 
    agent = name 
    agent = Agent(role,name)
    AGENT_REGISTRY[name] = agent
    print(f"{agent.name} Created")
    return agent
    
    
class Agent:
    def __init__(self,role,name):
        self.name = name
        self.role = role
        if self.role == "Manager":
            self.prompt = open("./personalAIprojects/AgentOrientedProgramming/prompts/Manager.txt","r",encoding="utf-8").read()
        else:
            self.prompt = open("./personalAIprojects/AgentOrientedProgramming/prompts/agent.txt","r",encoding="utf-8").read()
        self.task = ""
        self.model = "gpt-5-mini"
        self.memory = []
        self.team_memory = ""
        pass
    def WriteFile(self, filename, content):
        import os
        
        directory = os.path.dirname(filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
            
    def DeleteFile(self,filename):
        directory = os.path.dirname(filename)
        if directory and not os.path.exists(directory):
            return
        else:
            os.remove(filename)  
            
      
    def Speak(self,Order):
        agent_tools = Management_tools if self.role == "Manager" else []
        self.answerpath = f"./personalAIprojects/AgentOrientedProgramming/teams/{self.name}/response.md"
        try:
            self.DeleteFile(self.answerpath)
        except FileNotFoundError:
            print("notfound")
            
        self.task = Order
        messages=[
                    {"role": "system","content": self.prompt},
                    *self.memory,
                    {"role": "user","content": self.task}
            ]
        self.response = client.responses.create(
            model=self.model,
            instructions=self.prompt,
            tools = agent_tools,
            input=messages
        )
        messages += self.response.output
        functioncalls = False
        
        for item in self.response.output:
            if item.type == "function_call":
                functioncalls = True
                if item.name == "SpawnAgent":
                    spawn = SpawnAgent(**json.loads(item.arguments))
                    
                    messages.append({
                        "type": "function_call_output",
                        "call_id": item.call_id,
                        "output": json.dumps({
                        "role": spawn.role,
                        "name":spawn.name
                        })
                    })
                    
        if functioncalls:
            self.response = client.responses.create(
                model=self.model,
                instructions=self.prompt,
                tools=agent_tools,
                input=messages,
            )
        
        self.WriteFile(self.answerpath,str(self.response.output_text))
        self.memory.append({"role": "user","content": self.task})
        self.memory.append({"role": "assistant","content": self.response.output_text})
        print(f"\n{self.name}'s Output:\n")
        #print(self.response.model_dump_json(indent=2))
        print("\n" + self.response.output_text)
        


        
    
