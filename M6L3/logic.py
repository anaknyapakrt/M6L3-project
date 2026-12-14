from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=15000))


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardSet(BaseModel):
    cards: list[Flashcard]


def generate_flashcards(notes: str, count: int = 5) -> FlashcardSet:
    prompt = (
        f"Turn the following study notes into {count} clear, concise flashcards "
        f"focused on key concepts and definitions:\n\n{notes}"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=FlashcardSet,
        ),
    )
    return FlashcardSet.model_validate_json(response.text)


if __name__ == "__main__":
    deck = generate_flashcards("HTTP 200 means OK. HTTP 404 means Not Found.", count=2)
    for card in deck.cards:
        print(card.question, "->", card.answer)