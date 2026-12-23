# Day 3 – Open and Closed Models

## What I Learned

- Difference between open-weight and closed models.
- Running AI models locally using Ollama.
- Using cloud models through Groq API.
- Comparing models based on speed, quality and response time.
- Understanding the LangChain ecosystem.

## Model Comparison

| Model | Average Time | Quality Score |
|---|---:|---:|
| Groq Large | 1.33 seconds | 5/5 |
| Groq Small | 0.79 seconds | 4/5 |
| Ollama Local | 51.95 seconds* | 3/5 |

*Ollama average is based on two successful responses. The third response failed due to a memory allocation error.*

## Observations

- **Groq Large:** Provided detailed and comprehensive answers with good explanations.
- **Groq Small:** Responded faster and provided clear answers with fewer details.
- **Ollama Local:** Successfully generated two answers but took longer and encountered a memory allocation error on the third question.

## Key Takeaway

I learned that cloud models can provide faster responses, while local models allow AI processing on my own laptop. Choosing a model depends on speed, answer quality, privacy and available hardware resources.

## Model Selected for StudyBuddy

I would prefer a Groq model because it provides fast responses and good answer quality, which is useful for a beginner-friendly learning assistant.