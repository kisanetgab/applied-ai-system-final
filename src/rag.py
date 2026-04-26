# src/rag.py
import os
import anthropic
from dotenv import load_dotenv
from src.retriever import retrieve_songs, format_context
from src.logger import log_interaction

load_dotenv()

def generate_recommendation(user_prefs: dict):
    """Retrieve relevant songs and pass as context to Claude for a personalized recommendation."""

    # Step 1: Retrieve top matching songs
    retrieved = retrieve_songs(user_prefs)
    context = format_context(retrieved)

    # Step 2: Build the prompt
    prompt = f"""You are a music recommendation assistant.

A user has the following preferences:
- Favorite genre: {user_prefs['favorite_genre']}
- Favorite mood: {user_prefs['favorite_mood']}
- Target energy level (0-1): {user_prefs['target_energy']}
- Likes acoustic music: {user_prefs['likes_acoustic']}

{context}

Based on the retrieved songs above, give a warm, personalized music recommendation. 
Explain why the top song fits this user's taste. Keep it to 3-4 sentences."""

    # Step 3: Call Claude API
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    result = message.content[0].text

    # Step 4: Log the interaction
    log_interaction(user_prefs, len(retrieved), result)
    return result, retrieved