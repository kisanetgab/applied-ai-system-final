# src/main.py
from src.rag import generate_recommendation

def display_rag_recommendation(profile_name: str, user_prefs: dict):
    print(f"\n{'='*60}")
    print(f"Profile: {profile_name}")
    print(f"{'='*60}")
    print(f"Preferences: {user_prefs}")
    print("\n🔍 Retrieving songs from knowledge base...")
    
    response, retrieved = generate_recommendation(user_prefs)
    
    print(f"\n📋 Top {len(retrieved)} retrieved songs:")
    for i, (song, score, explanation) in enumerate(retrieved, 1):
        print(f"  {i}. {song['title']} by {song['artist']} (score: {score:.2f})")
    
    print(f"\n🤖 AI Recommendation:")
    print(response)

def main():
    # Profile 1 — High Energy Pop
    display_rag_recommendation("High-Energy Pop Lover", {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.85,
        "likes_acoustic": False,
    })

    # Profile 2 — Chill Lofi
    display_rag_recommendation("Chill Lofi Listener", {
        "favorite_genre": "lofi",
        "favorite_mood": "chill",
        "target_energy": 0.38,
        "likes_acoustic": True,
    })

    # Profile 3 — Intense Rock
    display_rag_recommendation("Intense Rock Fan", {
        "favorite_genre": "rock",
        "favorite_mood": "intense",
        "target_energy": 0.88,
        "likes_acoustic": False,
    })

if __name__ == "__main__":
    main()