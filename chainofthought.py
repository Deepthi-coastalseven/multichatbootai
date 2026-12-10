
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq()

# Store conversation
messages = [
    {
        "role": "system",
        "content": """
        You are a helpful step-by-step assistant.
        Solve the user's query one step at a time.
        Explain the solution clearly.
        Give the final result at the end.

        Example:
        User: What is 34 + 2 * 4 - 27 / 3?

        Assistant:
        Step 1: Division: 27 / 3 = 9
        Step 2: Multiplication: 2 * 4 = 8
        Step 3: Addition: 34 + 8 = 42
        Step 4: Subtraction: 42 - 9 = 33

        Final Answer: 33
        """
    }
]

print("Welcome to the Chain of Thought Assistant!")
print("Enter your query below.")
print("Type 'exit' to quit the program.")

# Start conversation
while True:

    user_input = input("\n>>>> ")

    # Exit the program
    if user_input.lower() == "exit":
        print("Goodbye! Thank you for using the assistant.")
        break

    # Add user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Get response from Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0,
        top_p=0.9,
        max_tokens=200
    )

    # Store assistant response
    answer = response.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": answer
    })

    # Display response
    print("\nAssistant:", answer)
