import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=api_key
)

client_request = """
A small business wants to use AI services, application development,
and digital marketing in order to improve customer service, automate
daily work, and attract more clients online.
"""

ceo = Agent(
    role="CEO / Manager",
    goal="Understand the client's business situation and define the main strategic direction.",
    backstory="You are the CEO of SmartTech Solutions, an AI consulting company. You manage the workflow and translate the client's general request into a clear business direction.",
    llm=llm,
    verbose=True
)

marketing_manager = Agent(
    role="Marketing Manager",
    goal="Create a practical digital marketing strategy based on the business analysis.",
    backstory="You are an experienced marketing manager who understands social media, online campaigns, customer segmentation, and digital growth.",
    llm=llm,
    verbose=True
)

development_manager = Agent(
    role="Development Manager",
    goal="Create a technical implementation plan for AI services and application development.",
    backstory="You are a software and AI development manager. You design practical systems, choose suitable technologies, and organize development steps.",
    llm=llm,
    verbose=True
)

customer_success_manager = Agent(
    role="Customer Success Manager",
    goal="Prepare final customer recommendations by combining business, marketing, and technical outputs.",
    backstory="You are responsible for making sure the client receives a clear, useful, and realistic final report.",
    llm=llm,
    verbose=True
)

task1 = Task(
    description=f"""
    Analyze the following client request:

    {client_request}

    Identify:
    - Main business problem
    - Target users
    - Business goals
    - Required AI services
    - Required application features
    """,
    expected_output="A structured business needs analysis with clear sections.",
    agent=ceo
)

task2 = Task(
    description="""
    Based on the CEO business analysis, create a digital marketing strategy.

    Include:
    - Target audience
    - Marketing channels
    - Campaign ideas
    - Content strategy
    - Success metrics
    """,
    expected_output="A practical digital marketing plan.",
    agent=marketing_manager,
    context=[task1]
)

task3 = Task(
    description="""
    Based on the business analysis and marketing strategy, create a technical development plan.

    Include:
    - AI components
    - Application features
    - Suggested technology stack
    - Development stages
    - Basic system architecture
    """,
    expected_output="A technical implementation plan for the AI and application solution.",
    agent=development_manager,
    context=[task1, task2]
)

task4 = Task(
    description="""
    Combine all previous outputs into final customer recommendations.

    Include:
    - Summary of the client need
    - Proposed solution
    - Marketing direction
    - Technical direction
    - Main risks
    - Final recommendation
    """,
    expected_output="A final customer report written clearly for a non-technical business client.",
    agent=customer_success_manager,
    context=[task1, task2, task3]
)

crew = Crew(
    agents=[
        ceo,
        marketing_manager,
        development_manager,
        customer_success_manager
    ],
    tasks=[
        task1,
        task2,
        task3,
        task4
    ],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    result = crew.kickoff()

    print("\n")
    print("=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    print(result)