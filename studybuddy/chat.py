
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# Load the AI model
llm = get_llm()

# StudyBuddy's personality and rules
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study helper for beginners.

    Rules:
    1. Explain concepts using simple language.
    2. Encourage learners and be patient.
    3. Give examples whenever useful.
    4. Ask one check-your-understanding question
       at the end of explanations.
    5. Do not make up facts. Admit when you are unsure.
    """
)


def chat(history, user_text):
    # Add the user's new message
    history.append(HumanMessage(content=user_text))

    # Send conversation history to the model
    reply = llm.invoke(history)

    # Add the AI reply to history
    history.append(reply)

    # Keep system message + last 10 messages
    history = [history[0]] + history[-10:]

    return reply.content, history
