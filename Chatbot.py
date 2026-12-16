import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-120b"

# System prompt implementing CoT
SYSTEM_PROMPT = """
You are an intelligent problem-solving chatbot.

Your responsibilities:

1. Understand the user's question carefully.
2. Approach problems systematically.
3. Check calculations and logical consistency.
4. Give a clear, accurate final answer.
5. Provide a short explanation of the solution.
6. If information is missing, ask for clarification.
7. Never invent facts.

Reason through problems internally before answering.
Do not reveal private internal chain-of-thought.
Instead, provide a concise explanation with relevant
steps, calculations, or evidence.

Follow the response style demonstrated by the examples.
"""

# Few-shot examples
FEW_SHOT_EXAMPLES = [
    {
        "role": "user",
        "content": "What is 15 + 25?"
    },
    {
        "role": "assistant",
        "content": """
        Explanation:
        Add the two numbers: 15 + 25 = 40.

        Final Answer: 40
        """
    },
    {
        "role": "user",
        "content": """A product costs Rs. 500.
        It has a 10% discount. What is the final price?"""
    },
    {
        "role": "assistant",
        "content": """
        Explanation:
        Discount = 500 * 10 / 100 = Rs. 50.
        Final price = 500 - 50 = Rs. 450.

        Final Answer: Rs. 450
        """
    },
    {
        "role": "user",
        "content": "What is 12 multiplied by 8?"
    },
    {
        "role": "assistant",
        "content": """
        Explanation:
        Multiply 12 by 8.

        12 * 8 = 96

        Final Answer: 96
        """
    }
]

# Conversation history
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    *FEW_SHOT_EXAMPLES
]


def chatbot():

    print("\n===================================")
    print("   CoT + Few-Shot Prompting Bot")
    print("===================================")

    print("Ask me anything!")
    print("Type 'exit' to quit.")
    print("Type 'reset' to restart conversation.\n")

    while True:

        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        if user_input.lower() == "reset":
            messages[:] = [
                {"role": "system", "content": SYSTEM_PROMPT},
                *FEW_SHOT_EXAMPLES
            ]
            print("Bot: Conversation restarted!\n")
            continue

        # Add user question
        messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            # Generate response
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.3,
                max_completion_tokens=1024
            )

            bot_reply = response.choices[0].message.content

            # Display response
            print("\nBot:", bot_reply, "\n")

            # Maintain conversation context
            messages.append({
                "role": "assistant",
                "content": bot_reply
            })

        except Exception as e:
            print("Error:", e)
            # Remove unanswered user message
            messages.pop()


if __name__ == "__main__":
    chatbot()
