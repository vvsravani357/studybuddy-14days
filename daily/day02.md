# Day 2 – First LLM API Call

## What I Learned

- Virtual environments and package installation.
- What LangChain is and how it connects to LLMs.
- How APIs allow Python applications to communicate with AI models.
- Why API keys must be kept secret.
- System, Human and AI messages.
- Temperature and maximum token settings.

## Practical Implementation

- Created a Python virtual environment.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Generated a Groq API key.
- Created a `.env` file to store the API key.
- Implemented `get_llm()` in `studybuddy/llm.py`.
- Successfully tested my first LLM API call.

## Challenge Observations

**Patient Teacher:** The response was simple, friendly and easy for beginners to understand.

**Strict Examiner:** The response was more formal and focused on giving a clear definition.

**Cricket Friend:** The response used a cricket example to explain the concept in an interesting way.

**Temperature 0 vs Temperature 1:** Temperature 0 gave a more predictable response, while Temperature 1 allowed more variation in the response.

## Key Takeaway

Today, I learned how to connect a Python application to a Large Language Model using LangChain and the Groq API.