
# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless and do not automatically remember previous calls.
- Conversation history helps chatbots maintain context.
- Longer histories use more tokens and can reach context limits.
- Trimming removes older messages while keeping recent context.
- System messages define the chatbot's persona and behaviour.

## Implementation
- Built a terminal chatbot with conversation history.
- Tested memory before and after trimming.
- Created `studybuddy/chat.py` with a reusable chat() function.
- Added StudyBuddy's friendly persona and response rules.
- Implemented history trimming to keep the system message and last 10 messages.

## Testing and Observations
- Before trimming, StudyBuddy remembered my name and exam date after unrelated questions.
- After trimming, it forgot the older information because those messages were removed.
- Tested the reusable chat module successfully.

## Key Takeaway
LLMs need conversation history to maintain context across calls. 
Trimming helps control the amount of history sent to the model.

**Status: Day 6 Completed**
