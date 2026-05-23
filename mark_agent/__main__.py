import uvicorn
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentSkill
)
from a2a.server.request_handlers import DefaultRequestHandler
from agent_executor import MarkAgentExecutor
from a2a.server.tasks import InMemoryTaskStore
from a2a.server.apps import A2AStarletteApplication

from agent import MarkAgent

def main(host = "localhost", port = 8081):

    skill = AgentSkill(
        id="schedule_football",
        name="Scheduling tool for football",
        description="Helps finding Mark's availability",
        tags=["scheduling", "football"],
        examples=["Are you free to play ffootball on 2025-05-25?"]
    )

    agent_card = AgentCard(
        name="Mark's Agent",
        description="Helps in scheduling football games",
        url=f"http://{host}:{port}/",
        version="1.0.0",
        default_input_modes=MarkAgent.SUPPORTED_CONTENT_TYPES,
        default_output_modes=MarkAgent.SUPPORTED_CONTENT_TYPES,
        capabilities=AgentCapabilities(),
        skills=[skill]
    )

    request_handler = DefaultRequestHandler(
        agent_executor=MarkAgentExecutor(),
        task_store=InMemoryTaskStore(),
    )

    server = A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler
    )

    uvicorn.run(server.build(), host=host, port=port)

if __name__ == "__main__":
    main()