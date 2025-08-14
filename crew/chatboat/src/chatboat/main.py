#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from chatboat.crew import Chatboat

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    while True:
        user_input = input("You: ")
        print(f"User: {user_input}")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye! It was nice talking to you.")
            break
        inputs = {
            'user_message': user_input
        }
        print(f"Inputs: {inputs}")
        try:
            response = Chatboat().crew().kickoff(inputs)

            if isinstance(response, dict) and response.get("action") == "request_info":
                print(f"Chatbot: {response['message']}")
                continue

            print(f"Assistant: {response}")
        except Exception as e:
            raise Exception(f"An error occurred while running the crew: {e}")

