import uvicorn

from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCard, AgentSkill, AgentCapabilities
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.apps import A2AStarletteApplication

from agent_executor import GreetingAgentExecutor


def main():

    greeting_skill = AgentSkill(
        id="HelloWorld",
        name="Greet",
        description="Return a Greeting",
        tags=["Greeting"],
        examples=["Hey", "Hi", "Hello"],
    )

    # accessible via  http://localhost:8000/.well-known/agent.json
    agent_card = AgentCard(
        name="GreetingAgent",
        description="Simple greeting elon_agent",
        url="http://localhost:8000",
        default_input_modes=["text"],
        default_output_modes=["text"],
        skills=[greeting_skill],
        version="1.0.0",
        capabilities=AgentCapabilities()
    )

    request_handler = DefaultRequestHandler(
        agent_executor=GreetingAgentExecutor(),
        task_store=InMemoryTaskStore()
    )

    server = A2AStarletteApplication(
        http_handler=request_handler,
        agent_card=agent_card,
    )

    uvicorn.run(server.build(), host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()