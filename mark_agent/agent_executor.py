from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue

from agent import MarkAgent

class MarkAgentExecutor(AgentExecutor):
    def __init__(self):
        self.agent = MarkAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        query = context.get_user_input()
        response = await self.agent.invoke(query)
        return response


    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        return None