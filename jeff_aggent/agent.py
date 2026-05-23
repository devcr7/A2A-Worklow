from langchain.agents import  create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from tools import get_availability
import asyncio

load_dotenv()
memory = MemorySaver()

class JeffAgent():
    SUPPORTED_CONTENT_TYPES = ["text/plain", "text"]
    def __init__(self):
        self.model = ChatGroq(model = 'openai/gpt-oss-120b')
        self.tools = [get_availability]
        self.system_prompt = """
            You're a scheduling personal assistant for Jeff Bezos
            Use get_availability tool in case of knowing i Jef is available to play football
            If the question is unrelated to availability politely tell you're limited to availability service only
        """

        self.graph = create_agent(
            model=self.model,
            tools=self.tools,
            system_prompt=self.system_prompt,
            checkpointer=memory
        )

    async def get_response(self, query, context_id):
        inputs = {
            "messages": [HumanMessage(content=query)]
        }

        config = {"configurable": {"thread_id": context_id}}

        response = self.graph.invoke(inputs, config)
        messages = response["messages"]
        ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
        response = ai_messages[-1] if ai_messages else "No response"
        return {"content": response}

# elon_agent = JeffAgent()
# response = asyncio.run(elon_agent.get_response("Is Jef available 26 may 2026 this week for quick discussion of 15 mins?", 1))
# print(response)