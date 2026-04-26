# src/retriever.py
from src.recommender import load_songs, score_song
from typing import Dict, List

def retrieve_songs(user_prefs: Dict, csv_path: str = "data/songs.csv", k: int = 5) -> List[Dict]:
    """Retrieve top-k songs matching user preferences using score-based retrieval."""
    songs = load_songs(csv_path)
    scored = []
    for song in songs:
        score, explanation = score_song(user_prefs, song)
        scored.append((song, score, explanation))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:k]

def format_context(retrieved: List[tuple]) -> str:
    """Format retrieved songs into a context string for the Claude prompt."""
    lines = ["Here are the most relevant songs retrieved for this user:\n"]
    for i, (song, score, explanation) in enumerate(retrieved, 1):
        lines.append(
            f"{i}. \"{song['title']}\" by {song['artist']}\n"
            f"   Genre: {song['genre']} | Mood: {song['mood']} | "
            f"Energy: {song['energy']} | Acousticness: {song['acousticness']}\n"
            f"   Match score: {score:.2f} | Reasons: {explanation}\n"
        )
    return "\n".join(lines)