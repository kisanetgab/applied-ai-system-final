# evaluator.py
from src.rag import generate_recommendation

TEST_CASES = [
    {
        "profile": "High-Energy Pop",
        "prefs": {"favorite_genre": "pop", "favorite_mood": "happy", "target_energy": 0.85, "likes_acoustic": False},
        "expected_top_genre": "pop"
    },
    {
        "profile": "Chill Lofi",
        "prefs": {"favorite_genre": "lofi", "favorite_mood": "chill", "target_energy": 0.38, "likes_acoustic": True},
        "expected_top_genre": "lofi"
    },
    {
        "profile": "Intense Rock",
        "prefs": {"favorite_genre": "rock", "favorite_mood": "intense", "target_energy": 0.88, "likes_acoustic": False},
        "expected_top_genre": "rock"
    },
]

def run_evaluation():
    print("🧪 Running RAG System Evaluation\n" + "="*50)
    passed = 0
    for test in TEST_CASES:
        response, retrieved = generate_recommendation(test["prefs"])
        top_song = retrieved[0][0]
        result = "✅ PASS" if top_song["genre"] == test["expected_top_genre"] else "❌ FAIL"
        if result == "✅ PASS":
            passed += 1
        print(f"{result} | {test['profile']} → Top song: '{top_song['title']}' ({top_song['genre']})")
    print(f"\n📊 Results: {passed}/{len(TEST_CASES)} tests passed")

if __name__ == "__main__":
    run_evaluation()