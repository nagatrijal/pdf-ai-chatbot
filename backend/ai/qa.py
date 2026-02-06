from sklearn.metrics.pairwise import cosine_similarity

def ask_question(query, db):
    if db is None:
        return "• Please upload a PDF before asking questions."

    # Get relevant chunks
    docs = db.similarity_search(query, k=4)

    if not docs:
        return "• No relevant information found in the document."

    # ✅ Correct attribute
    embedding_model = db.embeddings

    query_embedding = embedding_model.embed_query(query)

    scored_sentences = []

    for doc in docs:
        sentences = doc.page_content.split(". ")

        for s in sentences:
            s = s.strip()
            if len(s) < 30:
                continue

            sentence_embedding = embedding_model.embed_query(s)

            score = cosine_similarity(
                [query_embedding],
                [sentence_embedding]
            )[0][0]

            scored_sentences.append((score, s))

    if not scored_sentences:
        return "• No relevant answer found."

    # Sort by similarity
    scored_sentences.sort(reverse=True, key=lambda x: x[0])

    # Return top bullet points
    bullets = [f"• {s}" for _, s in scored_sentences[:5]]
    return "\n".join(bullets)
