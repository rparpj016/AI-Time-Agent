


# @tool makes your Python function available as an agent tool.
# pytz handles different time zones.
# datetime gets the current date and time.
# get_current_time() returns the time for the requested location.

############## CODE DESCRIPTION #####################
# 1. Your agent has 4 main components
# 🟢 Component 1: Python libraries
# import os
# from datetime import datetime
# import pytz

# These are ordinary Python libraries. No LLM is needed to use them.

# os: Reads your Hugging Face token from your computer's environment.
# datetime: Gets the current date and time.
# pytz: Handles timezones around the world.

# Purpose: Perform the actual time calculation.

# 🔵 Component 2: AI agent framework
# from smolagents import CodeAgent, InferenceClientModel, tool

# Important correction: These are not LLMs themselves. They are components of the Hugging Face smolagents Python library.

# Component	Purpose
# CodeAgent	Coordinates the AI agent and executes its actions
# InferenceClientModel	Connects your agent to a hosted LLM
# tool	Makes your Python functions available to the agent

# Your actual LLM is:

#     model_id="Qwen/Qwen3-32B"

#     Purpose: Understand human language and decide which actions to take.

#     🟡 Component 3: Your custom tool
# @tool
# def get_current_time(timezone: str) -> str:

#     This is a Python function that you've made available to your AI agent.

#     For example:

#         get_current_time("Europe/London")

#         Python retrieves the current time.

#         The LLM doesn't calculate the time. It decides when and how to call this function.

#         🔴 Component 4: Hugging Face API token
#         HF_TOKEN = os.environ.get("HF_TOKEN")

#         Think of the token as an access key.

#         Your Python program runs on your computer, but the Qwen3-32B model runs on a remote inference provider accessed through Hugging Face.

#         The token allows Hugging Face to:

#             Authenticate: Identify your account.
#             Authorize: Check whether you can use the inference service.
#             Track usage: Associate model requests with your account and billing credits.

#             You need the token because you're accessing a hosted AI model.

#             If you ran a model locally using Ollama, you wouldn't need a Hugging Face token for local inference.

#             2. How everything works together

#             Imagine you type:

#                 "Hey mate, what's the time in Dubai?"

#                 Here's what happens:

#                     Step	Who performs it?	Action
#                     1	Python	Receives your question using input()
#                     2	CodeAgent	Sends the task to the AI model
#                     3	Hugging Face	Authenticates your token and routes the model request
#                     4	Qwen3-32B (LLM)	Understands the question and selects Asia/Dubai
#                     5	CodeAgent	Executes the Python tool selected by the LLM
#                     6	Python	Retrieves Dubai's current time
#                     7	Qwen3-32B	Produces the final response
#                     8	Python	Displays the answer

#                     For example:

#                         The current time in Dubai is 11:07 PM on 31 December 2026.

#                         3. Why do we need an LLM at all?

#                         This is the most important part!

#                         Without an LLM

#                         You must explicitly tell Python what to do:

#                             get_current_time("Asia/Dubai")

#                             Python executes your instructions.

#                             With an LLM

#                             You can write:

#                                 agent.run("Hey mate, do you know what time it is in Dubai?")

#                                 The LLM understands the natural-language request, identifies the location and decides which tool to execute.

#                                 That's what makes your program an AI agent rather than just a traditional Python script.

#                                 ⭐ In a nutshell

#                                 Remember these five things:

#                                     Python: Performs the actual operations.
#                                     smolagents: Provides the agent framework.
#                                     Qwen3-32B: The AI brain that understands requests and decides what to do.
#                                     Tools: Give the agent practical capabilities.
#                                     Hugging Face token: Authenticates access to the hosted AI model.

#                                     The key concept: An AI agent combines an LLM's ability to understand and decide with Python tools that can perform real actions.






#############End Code Description #####################


import os
from datetime import datetime
import pytz

from smolagents import CodeAgent, InferenceClientModel, tool


# STEP 1: Create a tool
@tool
def get_current_time(timezone: str) -> str:
    """
    Get the current time in a specified timezone.

    Args:
        timezone: IANA timezone name, e.g. Europe/London.
        """
    try:
        tz = pytz.timezone(timezone)
        current_time = datetime.now(tz)

        return current_time.strftime("%Y-%m-%d %H:%M:%S")

    except pytz.UnknownTimeZoneError:
        return f"Invalid timezone: {timezone}"


    # STEP 2: Check Hugging Face token
    HF_TOKEN = os.environ.get("HF_TOKEN")

    if not HF_TOKEN:
        raise ValueError("HF_TOKEN is missing.")


    # STEP 3: Connect to AI model
    model = InferenceClientModel(
        model_id="Qwen/Qwen3-32B",
        token=HF_TOKEN
    )


    # STEP 4: Create AI agent
    agent = CodeAgent(
        tools=[get_current_time],
        model=model,
        max_steps=5
    )


    # STEP 5: Ask the agent a question
    print("Starting my first AI agent...")

    #response = agent.run(
    #    "What is the current time do you think in  London, Dubai,Macedonia? "
    #    "Use the get_current_time tool."
    #)

    print("\nWelcome to My First AI Time Agent!")
    print("Ask me the current time in any city.")
    print("Type 'exit' to quit.\n")

    # while True:
    #     city = input("Enter a city: ").strip()

    #     if city.lower() == "exit":
    #         print("Goodbye!")
    #         break

    #     if not city:
    #         print("Please enter a city.")
    #         continue

    #     question = (
    #     f"What is the current time in {city}? "
    #     "Use the get_current_time tool. "
    #     "Return the city name and current time using final_answer()."
    #     )

    #     print(f"\nChecking the time in {city}...\n")

    #     try:
    #         response = agent.run(question)

    #         print("\nFINAL ANSWER:")
    #         print(response)
    #         print()

    #     except Exception as error:
    #         print(f"An error occurred: {error}")

    while True :
        user_question = input ("Ai Agent :").strip()
        if user_question.lower() == "exit" :
            print("AI Agent : GoodBye !!!")
            break
        if not user_question :
            continue
        try :
            response = agent.run(
                # Python F string
                f"""
                User question: {user_question}

                Instructions:
                    - Understand the user's question naturally.
                    - Identify the requested city or cities.
                    - Use the get_current_time tool to retrieve the current time.
                    - Always provide a friendly, professional response.
                    - Format the response as:
                        "The current time in [City] is [Time] on [Date]."
                        - Convert the time to a readable 12-hour format with AM/PM.
                        - If multiple cities are requested, list each city separately.
                        - Always use final_answer() to return the complete response.
                        """
                        # Python F string ends
                    )
            print("\nAI Agent :", response)
            print()
        except exception as error :
            pringt ("Error :", error)

            print("\nFINAL ANSWER:")
            print(response)

