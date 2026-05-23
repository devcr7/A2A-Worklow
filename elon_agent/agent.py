import uuid
import datetime

import httpx
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import ToolContext

from a2a.client import A2AClient, A2ACardResolver
from a2a.types import AgentCard, SendMessageRequest, MessageSendParams

from .tools import (
    book_badminton_court,
    list_court_availabilities,
)

load_dotenv()


class RemoteAgentConnection:
    """
    Represents a connection to a remote agent.
    Each connection wraps the A2A client,
    which sends messages to that agent over HTTP.
    """

    def __init__(self, agent_card: AgentCard, agent_url: str):
        self.agent_card = agent_card
        self.agent_url = agent_url

        self.http_client = httpx.AsyncClient(timeout=30)

        self.client = A2AClient(
            self.http_client,
            self.agent_card,
            self.agent_url,
        )

    async def send_message(
            self,
            message_request: SendMessageRequest,
    ):
        """Send a message to remote agent"""
        return await self.client.send_message(message_request)


class ElonAgent:
    def __init__(self, remote_agent_urls):
        self.remote_agent_urls = remote_agent_urls or []
        self.remote_connections = {}
        self.cards = {}
        self.agent = None

    def _get_instruction(self):
        """Prompt for host agent"""

        friends = "\n".join(
            [card.name for card in self.cards.values()]
        ) or "No friends yet"

        return f"""
            You are the Host Agent — a helpful coordinator who loves badminton.
            
            Your mission:
            - Ask friends for availability from tomorrow
            - Find a common time
            - Check court availability
            - Book a court when confirmed
            
            Friends:
            {friends}
            
            Today's date:
            {datetime.datetime.now()}
        """

    async def create_agent(self):
        await self._load_remote_agent()

        self.agent = Agent(
            model=LiteLlm(
                model="groq/llama-3.3-70b-versatile"
            ),
            name="elon_agent",
            description="Helps coordinate football games with friends",
            instruction=self._get_instruction(),
            tools=[
                self.send_message,
                book_badminton_court,
                list_court_availabilities,
            ],
        )

        return self.agent

    async def _load_remote_agent(self):
        async with httpx.AsyncClient() as client:
            for url in self.remote_agent_urls:
                resolver = A2ACardResolver(client, url)

                card = await resolver.get_agent_card()

                self.remote_connections[
                    card.name
                ] = RemoteAgentConnection(card, url)

                self.cards[card.name] = card

    async def send_message(
            self,
            agent_name: str,
            task: str,
            tool_context: ToolContext,
    ):
        """
        Send message to friend agent
        """

        connection = self.remote_connections.get(agent_name)

        if not connection:
            raise ValueError(
                f"Agent {agent_name} not found"
            )

        message_id = str(uuid.uuid4())

        payload = {
            "message": {
                "role": "user",
                "parts": [
                    {
                        "type": "text",
                        "text": task,
                    }
                ],
                "message_id": message_id,
            }
        }

        request = SendMessageRequest(
            id=message_id,
            params=MessageSendParams.model_validate(
                payload
            ),
        )

        response = await connection.send_message(
            request
        )

        print(
            f"[INFO] Sent message to {agent_name}"
        )

        return response


async def setup():
    friend_urls = [
        "http://localhost:8080",
        "http://localhost:8081",
    ]

    print("🌟 Starting Host Agent...")

    host = ElonAgent(
        remote_agent_urls=friend_urls
    )

    agent = await host.create_agent()

    print(
        "✅ Host Agent is ready to coordinate badminton games!"
    )

    return agent

root_agent = Agent(
    model=LiteLlm(model="groq/llama-3.3-70b-versatile"),
    name="elon_agent",
    description="Helps coordinate football games with friends",
    instruction="You are the Host Agent — a helpful coordinator who organizes badminton games with friends.",
    tools=[
        book_badminton_court,
        list_court_availabilities,
    ],
)