from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(description="Exactly four answer options")
    correct_index: int = Field(
        description="Index of the correct option, from 0 to 3"
    )


class QuizSet(BaseModel):
    questions: list[QuizQuestion] = Field(
        description="A list of three multiple-choice questions"
    )