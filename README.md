# StudyBuddy – 14 Days of AI Agents

## About the Project

StudyBuddy is a learning assistant AI Agent designed to help beginners learn Python Programming. It will provide simple explanations, examples, practice questions and learning resources. Over 14 days, I will gradually develop StudyBuddy by learning about AI agents, Large Language Models (LLMs), tools and other AI concepts.

## Learning Topic
Python Programming for Beginners

## Project Goal
To build an AI-powered study assistant that makes learning Python easier and more interactive.

## 14-Day Learning Progress

| Day | Topic | Status |
|---|---|---|
| Day 1 | Introduction to AI Agents – AI vs ML vs DL vs GenAI | Completed |
| Day 2 | Setting Up and Making My First LLM API Call | Completed |
| Day 3–14 | Upcoming Topics | Pending |

## Day 2 – Practical Work

- Created a Python virtual environment.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Generated and securely stored a Groq API key.
- Implemented `get_llm()` in `studybuddy/llm.py`.
- Successfully connected Python to an LLM using the Groq API.
- Experimented with different system prompts and temperature settings.

## Technologies Used

- Python
- LangChain
- Groq API
- python-dotenv

## Learning Journey

I will continue updating this repository with daily notes, code and practical exercises as I progress through the 14-day AI Agents challenge.

## 14-Day Learning Progress

| Day | Topic | Status |
|---|---|---|
| Day 1 | Introduction to AI Agents – AI vs ML vs DL vs GenAI | Completed |
| Day 2 | First LLM API Call using LangChain and Groq | Completed |
| Day 3 | Open and Closed Models – Groq, Ollama and LangChain | Completed |
| Day 4–14 | Upcoming Topics | Pending |

## Day 3 – Open and Closed Models

### What I Learned
- Difference between open-weight and closed AI models.
- Running AI models locally using Ollama.
- Using cloud-based models through Groq.
- Comparing models based on response time and answer quality.
- Understanding the LangChain ecosystem.

### Practical Implementation
- Installed Ollama and downloaded Llama 3.2 (1B).
- Compared Groq Large, Groq Small and Ollama Local.
- Tested the same three prompts on different models.
- Measured response times and evaluated answer quality.
- Updated `studybuddy/llm.py` to switch between Groq and Ollama using the `LLM_PROVIDER` environment variable.

### Model Comparison

| Model | Average Response Time | Quality Score |
|---|---:|---:|
| Groq Large | 1.33 seconds | 5/5 |
| Groq Small | 0.79 seconds | 4/5 |
| Ollama Local | 51.95 seconds* | 3/5 |

*Ollama average is based on two successful responses. The third response encountered a memory allocation error.*

### Model Selected for StudyBuddy

I selected Groq because it provided faster responses and good answer quality in my experiments.

## Technologies Used

- Python
- LangChain
- Groq API
- Ollama
- Llama 3.2
- python-dotenv

## Learning Journey

This repository will be updated daily with learning notes, practical implementations and experiments throughout the 14-day AI Agents challenge.
## Daily Progress

| Day | Date | Topics Covered | Status |
|---|---|---|---|
| Day 1 | 21/12/2026 | Introduction to AI Agents, AI vs ML vs DL vs GenAI, LLMs and Hallucinations | Completed |
| Day 2 | 22/12/2026 | First LLM API Call using LangChain and Groq | Completed |
| Day 3 | 23/12/2026 | Open and Closed Models, Groq, Ollama and Model Comparison | Completed |
| Day 4 | 24/12/2026 | Prompt Templates, LCEL, Output Parsers, Chains and Workflows | Completed |

### Day 4 – Key Learnings
- Created reusable prompt templates using variables.
- Built an explanation chain using LCEL.
- Used `StrOutputParser()` to get plain-text responses.
- Created a two-step study workflow.
- Used `.batch()` to process multiple topics.

### Technologies Used
- Python
- LangChain
- Groq API
- Ollama
- Python-dotenv

## Day 5 – Structured Output with Pydantic

- Created Pydantic schemas for flashcards and quizzes.
- Generated structured flashcards using `with_structured_output()`.
- Built a multiple-choice quiz generator.
- Added validation for quiz options and correct answer indices.
- Implemented an interactive terminal quiz with score calculation.
- Test result: 3/3.
## Day 6 – A Chatbot That Remembers

- Built a terminal chatbot with conversation history.
- Tested memory before and after trimming.
- Created a reusable chat module.
- Added a friendly StudyBuddy persona.
- Implemented history trimming to control conversation length.