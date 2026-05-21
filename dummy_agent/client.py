import uuid
from logging import root

import httpx
import asyncio
from a2a.client import A2ACardResolver, ClientFactory, ClientConfig
from a2a.types import TransportProtocol, Message, Role, TextPart, Part

BASE_URL="http://localhost:8000"
PUBLIC_AGENT_CARD_PATH="/.well-known/agent.json"

async def main():
    async with httpx.AsyncClient() as httpx_client:
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=BASE_URL)
        agent_card = await resolver.get_agent_card()
        print("Agent Card:", agent_card.model_dump_json(indent=2))

        supported = [TransportProtocol.jsonrpc]
        factory = ClientFactory(
            ClientConfig(httpx_client=httpx_client, supported_transports=supported),
        )

        a2a_client = factory.create(agent_card)
        print("A2A Client Initialized:")

        message = Message(
            role=Role.user,
            message_id=str((uuid.uuid4())),
            parts=[Part(root=TextPart(text="Hi how are you?!"))]
        )

        async for event in a2a_client.send_message(message):
            print("Response:", event.model_dump_json(indent=2))

if __name__ == "__main__":
    asyncio.run(main())