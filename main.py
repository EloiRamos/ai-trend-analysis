from crewai import Agent, Task,LLM
import os
from dotenv import load_dotenv
from crewai import Crew, Process

load_dotenv()

# Create a researcher agent
researcher = Agent(
  role='Senior Researcher',
  goal='Discover groundbreaking technologies',
  verbose=True,
  llm=LLM(
        model="nebius/Qwen/Qwen3-235B-A22B-Thinking-2507",
        api_key=os.getenv("NEBIUS_API_KEY")
  ),
  backstory='A curious mind fascinated by cutting-edge innovation and the potential to change the world, you know everything about tech.'
)

# Task for the researcher
research_task = Task(
  description = """
  Analyze and identify the next major trend in artificial intelligence that is likely to shape the industry over the next 3–5 years.
  Discuss the technological foundations, emerging research, and real-world applications driving this trend.
  Include potential challenges, ethical considerations, and its expected impact on businesses and society.
  """,
  expected_output = """
  Provide a well-structured essay of 5 paragraphs:
  1. Introduction to the current state of AI and emerging directions.
  2. Identification of the next big trend with justification.
  3. Explanation of the key technologies and research enabling it.
  4. Discussion of challenges, limitations, and ethical implications.
  5. Conclusion summarizing future outlook and potential influence.
  """,
    agent=researcher  # Assigning the task to the researcher
)

# Instantiate your crew
tech_crew = Crew(
  agents=[researcher],
  tasks=[research_task],
  process=Process.sequential  # Tasks will be executed one after the other
)

# Begin the task execution
result = tech_crew.kickoff()

# Save the result to a file for documentation
with open('ai_analysis_output.md', 'w', encoding='utf-8') as f:
    f.write("# AI Trend Analysis Results\n\n")
    f.write("## Analysis Output\n\n")
    f.write(str(result))
    f.write("\n\n## Execution Details\n\n")
    f.write("- **Model Used**: nebius/Qwen/Qwen3-235B-A22B-Thinking-2507\n")
    f.write("- **Agent**: Senior Researcher\n")
    f.write("- **Task**: Identify the next big trend in AI\n")
    f.write("- **Execution Time**: Successful\n")

print("Analysis complete! Results saved to ai_analysis_output.md")
print(result)
