from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm

# Model
model = LiteLlm(model="groq/llama-3.3-70b-versatile")

# Agent 1 - Research
researcher = LlmAgent(
    name="researcher",
    model=model,
    instruction="Research the topic the user asked about. Write detailed notes.",
    output_key="research_notes",
)

# Agent 2 - Summary
summarizer = LlmAgent(
    name="summarizer",
    model=model,
    instruction=""" Write a short 5-bullet-point summary using the following research:
        {research_notes}
        """,
    output_key="final_summary",
)

# Sequential Pipeline
root_agent = SequentialAgent(
    name="research_pipeline",
    sub_agents=[researcher, summarizer],
)
