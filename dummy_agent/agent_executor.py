import asyncio
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.utils import new_agent_text_message


class GreetingAgentExecutor(AgentExecutor):

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        await event_queue.enqueue_event(new_agent_text_message("Hello from Greeting Agent!"))

    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise Exception("Cancel not supported")



async def main():
    agent = GreetingAgentExecutor()
    greeting = await agent.invoke()
    print(greeting)

if __name__ == "__main__":
    asyncio.run(main())