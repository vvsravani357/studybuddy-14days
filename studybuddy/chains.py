from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet
from studybuddy.schemas import FlashcardSet, QuizQuestion, QuizSet
# Load the AI model
llm = get_llm()

# Create explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

# Create explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()

# Prompt for generating revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)

# Create the study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

# Create a structured flashcard generator
card_maker = get_llm().with_structured_output(FlashcardSet)


def make_flashcards(topic):
    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )
    return result


# Create a structured quiz generator
quiz_maker = get_llm().with_structured_output(QuizSet)


def make_quiz(topic):
    result = quiz_maker.invoke(
        f"Create exactly 3 beginner-friendly multiple-choice "
        f"questions about {topic}. Each question must have "
        f"exactly 4 options and one correct answer. "
        f"correct_index must be between 0 and 3."
    )

    for question in result.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index.")

    return result.questions
