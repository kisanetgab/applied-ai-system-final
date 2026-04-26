# Model Card: RAG-Powered Music Recommendation System

## Model Overview
**System Name:** RAG-Powered Music Recommendation System  
**Base Project:** Module 3 — Music Recommender Simulation  
**AI Feature:** Retrieval-Augmented Generation (RAG)  
**Language Model:** Claude (Anthropic API)  
**Developer:** Kisanet Gabreselassie  
**Course:** CodePath AI110 — Foundations of AI Engineering  

---

## Intended Use
This system is designed to recommend music to users based on their taste preferences (genre, mood, energy level, and acoustic preference). It retrieves relevant songs from a local knowledge base and uses Claude AI to generate a personalized, natural-language recommendation explaining why the top song fits the user.

**Intended users:** Music listeners who want personalized recommendations with explanations.  
**Intended use cases:** Personal music discovery, playlist curation, mood-based listening.  
**Out-of-scope uses:** This system should not be used for commercial music licensing, artist promotion, or any application requiring real-time streaming data.

---

## System Architecture
The system follows a classic RAG pipeline:
1. **Retriever** — scores songs from `data/songs.csv` against user preferences using weighted attribute matching
2. **Prompt Builder** — formats retrieved songs as context for the language model
3. **Generator** — Claude API generates a personalized recommendation using the retrieved context
4. **Logger** — all interactions are logged to `logs/interactions.log`
5. **Evaluator** — automated test harness checks retrieval accuracy across predefined profiles

---

## Training Data and Knowledge Base
The knowledge base (`data/songs.csv`) contains 15 songs with the following attributes: title, artist, genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. This dataset was created manually for simulation purposes and does not represent a real-world music catalog.

---

## Limitations and Biases

**Dataset limitations:**
- The knowledge base only contains 15 songs, which severely limits recommendation diversity.
- Songs were manually curated and may over-represent certain genres (pop, lofi, rock) while underrepresenting others (R&B, hip-hop, classical, Latin, etc.).
- The dataset contains no songs by artists from underrepresented communities, which could create cultural bias in recommendations.

**Algorithmic limitations:**
- The scoring system uses exact genre and mood matching, meaning a user who likes "indie pop" will not match songs labeled "pop" even if they are similar.
- Energy similarity is calculated as a simple absolute difference, which does not capture the nuanced relationship between energy and user enjoyment.
- The system cannot learn or adapt from user feedback — it has no memory of past interactions.

**Filter bubble risk:**
- Because the system heavily weights genre matching, users may consistently receive recommendations within a narrow genre range, limiting musical discovery.

---

## Potential Misuse
- **Manipulated recommendations:** If the knowledge base is modified to inject certain songs, the system could be used to artificially promote specific artists.
- **Prevention:** In a production system, the knowledge base should be curated by a trusted source and audited regularly.

---

## Evaluation and Testing

The system was evaluated using an automated test harness (`evaluator.py`) that runs 3 predefined user profiles and checks whether the top retrieved song matches the expected genre.

**Results:**
```
✅ PASS | High-Energy Pop → Top song: 'Sunrise City' (pop)
✅ PASS | Chill Lofi → Top song: 'Rain Protocol' (lofi)
✅ PASS | Intense Rock → Top song: 'Iron Will' (rock)
📊 Results: 3/3 tests passed
```

**What worked:** The scoring algorithm reliably retrieved genre-matched songs for clear preference profiles.  
**What didn't:** Edge cases with conflicting preferences (e.g., high energy + acoustic) produced lower confidence scores and less intuitive results.  
**Surprise finding:** The quality of Claude's generated recommendation was directly dependent on the quality of the retrieved context — when retrieval was accurate, the AI explanation was highly relevant and natural.

---

## AI Collaboration Reflection

**Helpful instance:** Claude helped me design the modular file structure (retriever.py, rag.py, logger.py) early in the project. This suggestion kept the codebase clean and made debugging significantly easier — each component could be tested independently without affecting the others.

**Flawed instance:** When I initially asked Claude to use `google.generativeai` for the Gemini API, it suggested a deprecated package that threw a FutureWarning and ultimately failed due to quota issues. The suggestion was outdated and cost me time troubleshooting an API that wasn't going to work for my use case.

---

## Ethical Reflection

Building this system made me think carefully about how recommendation algorithms shape what people discover. Even a simple 15-song dataset can create filter bubbles — imagine the same effect at Spotify's scale with millions of songs and billions of users. Responsible AI in this space means intentionally diversifying training data, auditing for cultural bias, and giving users transparency into why they are receiving certain recommendations.

---

## Future Improvements
- Expand the knowledge base to 100+ songs with more diverse genres and artists
- Add semantic similarity using vector embeddings for more nuanced retrieval
- Implement user feedback loop so the system learns from past interactions
- Add confidence scoring to flag low-quality retrievals before sending to the LLM
- Build a Streamlit UI for interactive use