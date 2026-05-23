from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue

from agent import JeffAgent

class JeffAgentExecutor(AgentExecutor):
    def __init__(self):
        self.agent = JeffAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        query = context.query
        context_id = context.context_id

        response = await self.agent.get_response(query, context_id)
        return response["content"]


    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        return None