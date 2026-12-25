# Day 5 – Structured Output with Pydantic

## What I Learned
- Why structured output is better than plain text for applications.
- Pydantic models and data validation.
- Using `with_structured_output()` to generate structured responses.
- Creating flashcards and multiple-choice quizzes.

## Implementation
- Created `Flashcard`, `FlashcardSet`, `QuizQuestion`, and `QuizSet` schemas.
- Implemented `make_flashcards(topic)` to generate five flashcards.
- Implemented `make_quiz(topic)` to generate three multiple-choice questions.
- Added validation for four options and correct answer indices (0–3).
- Built an interactive terminal quiz with answer checking and score calculation.

## Testing
- Successfully generated Python flashcards.
- Tested the quiz with three questions.
- Final test score: 3/3.

## Key Takeaway
Structured output makes AI responses easier to validate and use in real applications.

**Status: Day 5 Completed**