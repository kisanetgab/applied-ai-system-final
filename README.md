# 🎵 RAG-Powered Music Recommendation System

An applied AI system that extends a content-based music recommender into a full Retrieval-Augmented Generation (RAG) pipeline using Claude AI.

## 📌 Base Project
This project extends **Module 3: Music Recommender Simulation** — a Python-based content-based filtering system that scored songs against user taste profiles using weighted attributes like genre, mood, energy, and acousticness. The original system ranked songs using a scoring algorithm but had no AI-generated explanations or retrieval pipeline.

## 🧠 What This System Does
This upgraded system retrieves the most relevant songs from a local knowledge base using score-based matching, then passes the retrieved context to Claude AI to generate a warm, personalized music recommendation with a natural language explanation. This is a classic RAG architecture: retrieve first, then generate.

## 🏗️ System Architecture
![System Architecture](assets/architecture.png)

**Data flow:**
1. User profile (genre, mood, energy, acoustic preference) is passed to the Retriever
2. Retriever scores all songs in `data/songs.csv` and returns the top 5 matches
3. Retrieved songs are formatted into a context string
4. Context + user preferences are sent to Claude API as a prompt
5. Claude generates a personalized recommendation
6. Response is logged to `logs/interactions.log` and displayed to the user

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/kisanetgab/applied-ai-system-final.git
cd applied-ai-system-final
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up your API key
Create a `.env` file in the root of the project:
```
ANTHROPIC_API_KEY=your-api-key-here
```

### 4. Run the system
```bash
python -m src.main
```

### 5. Run the evaluator
```bash
python evaluator.py
```

## 💬 Sample Interactions

### Profile 1: High-Energy Pop Lover
**Input:**
```python
{"favorite_genre": "pop", "favorite_mood": "happy", 
 "target_energy": 0.85, "likes_acoustic": False}
```
**Retrieved:** Sunrise City (score: 4.47), Gym Hero (3.42), Rooftop Lights (1.91)

**AI Output:**
> I'd love to recommend "Sunrise City" by Neon Echo for you! This track is a perfect match — it's an upbeat pop song with that happy, feel-good vibe you love, and its energy level of 0.82 sits right in your sweet spot.

---

### Profile 2: Chill Lofi Listener
**Input:**
```python
{"favorite_genre": "lofi", "favorite_mood": "chill", 
 "target_energy": 0.38, "likes_acoustic": True}
```
**Retrieved:** Rain Protocol (score: 4.00), Library Rain (3.97), Midnight Coding (3.96)

**AI Output:**
> I'd love to recommend "Rain Protocol" by LoRoom! This track hits all your preferences perfectly — it's got that signature lofi vibe with a beautifully chill mood, and with an acousticness score of 0.8, it delivers those warm, organic sounds that make lofi so comforting.

---

### Profile 3: Intense Rock Fan
**Input:**
```python
{"favorite_genre": "rock", "favorite_mood": "intense", 
 "target_energy": 0.88, "likes_acoustic": False}
```
**Retrieved:** Iron Will (score: 4.50), Storm Runner (4.47), Gym Hero (2.45)

**AI Output:**
> I'd highly recommend "Iron Will" by Voltline — it's an absolute perfect fit! This track hits all your preferences: it's a hard-hitting rock song with that intense energy you crave, clocking in at exactly 0.88 energy level.

## 🔧 Design Decisions
- **Score-based retrieval over vector embeddings:** I chose cosine-style weighted scoring over ChromaDB/embeddings to keep the system lightweight, interpretable, and dependency-free. This makes the retrieval logic fully transparent and easy to debug.
- **Claude as the generation layer:** Rather than just printing ranked songs, Claude adds a personalization layer that explains *why* a song fits — making the output feel human and useful.
- **Modular design:** Retrieval, generation, and logging are fully separated into `retriever.py`, `rag.py`, and `logger.py` so each component can be tested and swapped independently.

## 🧪 Testing Summary
The evaluator runs 3 predefined profiles and checks whether the top retrieved song matches the expected genre.

```
✅ PASS | High-Energy Pop → Top song: 'Sunrise City' (pop)
✅ PASS | Chill Lofi → Top song: 'Rain Protocol' (lofi)
✅ PASS | Intense Rock → Top song: 'Iron Will' (rock)
📊 Results: 3/3 tests passed
```

The system performed consistently across all test cases. The scoring algorithm proved reliable for clear genre/mood matches. Edge cases with conflicting preferences (e.g., high energy + acoustic) showed lower confidence scores, which is expected behavior.

## 🎥 Demo Walkthrough
[Demo Walkthrough](https://www.loom.com/share/4f7cadd9c7c346bebed1ec28fba0ff51)


## 💡 Reflection
This project taught me how RAG systems work in practice — that the quality of retrieval directly determines the quality of generation. I also learned that modularity matters: separating retrieval from generation made debugging much easier and made the system more trustworthy. Building an evaluator forced me to think about what "working correctly" actually means for an AI system.

## 📁 Project Structure
```
applied-ai-system-final/
├── data/
│   └── songs.csv
├── src/
│   ├── main.py
│   ├── recommender.py
│   ├── retriever.py
│   ├── rag.py
│   └── logger.py
├── tests/
│   └── test_recommender.py
├── assets/
│   └── architecture.png
├── logs/
│   └── interactions.log
├── evaluator.py
├── model_card.md
├── requirements.txt
└── README.md
```