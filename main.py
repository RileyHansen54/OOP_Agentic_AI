import os
from dotenv import load_dotenv
load_dotenv(override=True)
from openai import OpenAI
client = OpenAI()
from Agents import *



agent0 = Agent("Manager","Igris")
agent0.Speak("Hi Igris please spawn 5 agents called Worker_number. let me know when you're done")

# for i in range(0,3):
#     agent1.Speak(open("./personalAIprojects/AgentOrientedProgramming/teams/agent0/response.md","r",encoding="utf-8").read())
#     print("\n\n")
#     agent0.Speak(open("./personalAIprojects/AgentOrientedProgramming/teams/agent1/response.md","r",encoding="utf-8").read())
    


# print(open("./personalAIprojects/AgentOrientedProgramming/teams/agent0/response.md","r",encoding="utf-8").read())

AGENT_REGISTRY["Worker_1"].Speak("hello Worker1. How are you")
AGENT_REGISTRY["Worker_2"].Speak("hello Worker2.How are you ")