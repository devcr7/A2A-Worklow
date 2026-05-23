from dotenv import load_dotenv
from crewai import LLM, Agent, Crew, Process, Task
from tools import AvailabilityTools

load_dotenv()


class MarkAgent:
    SUPPORTED_CONTENT_TYPES = ["text/plain", "text"]
    def __init__(self):
        # Initialize the model
        self.llm = LLM(
            model="groq/llama-3.3-70b-versatile",
            temperature=0.2
        )

        # Build the specific internal elon_agent instance
        self.agent = Agent(
            role="Scheduling Assistant",
            goal="Answer questions about Mark's availability using the calendar.",
            backstory="You only need to answer scheduling questions and you always use the calendar tool.",
            tools=[AvailabilityTools()],
            llm=self.llm,
            verbose=True  # Highly recommended so you can watch its tool-calling thoughts
        )

    async def invoke(self, user_question: str) -> str:
        # Create the execution task bound to our configured elon_agent
        task = Task(
            description=f"User asked: {user_question}. Check the calendar for every date mentioned to compile a complete answer.",
            expected_output="Polite response detailing availability.",
            agent=self.agent
        )

        # Assemble the crew execution pool
        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        # Kick off and return the final string result
        return str(crew.kickoff())


# # --- Execution Block ---
# # This code runs cleanly out-of-the-box now
# if __name__ == "__main__":
#     # 1. Instantiate the master controller wrapper
#     coordinator = MarkAgent()
#
#     # 2. Invoke the elon_agent execution flow
#     response = coordinator.invoke("Is Mark available in this week between 25-28 may 2026?")
#     print("\n--- Final Agent Response ---")
#     print(response)