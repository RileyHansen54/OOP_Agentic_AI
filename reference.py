
import os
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
    name = Agent(role,name)
    print(f"{name.name} Created")
    
    
class Agent:
    def __init__(self,role,name):
        self.name = name
        self.role = role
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
        self.answerpath = f"./personalAIprojects/AgentOrientedProgramming/teams/{self.name}/response.md"
        self.DeleteFile(self.answerpath)
        self.task = Order
        messages=[
                    {"role": "system","content": self.prompt},
                    *self.memory,
                    {"role": "user","content": self.task}
            ]
        self.response = client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        
        
        self.WriteFile(self.answerpath,str(self.response.choices[0].message.content))
        self.memory.append({"role": "user","content": self.task})
        self.memory.append({"role": "assistant","content": self.response.choices[0].message.content})
        print(self.response.choices[0].message.content)
        
    
