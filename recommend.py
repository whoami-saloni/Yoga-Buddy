from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from embedding import hybrid_embeddings
from sentence_transformers import SentenceTransformer, util
def parse_query(query):
    query = query.lower()
    
    # Default values
    goal = None
    level = None
    
    # Detect weight goal
    if "weight loss" in query or "lose weight" in query:
        goal = 1
    elif "weight gain" in query or "gain weight" in query:
        goal = 2
    
    # Detect level
    if "beginner" in query or "easy" in query:
        level = 1
    elif "intermediate" in query:
        level = 2
    elif "advanced" in query:
        level = 3
    
    # Clean query (remove filter words)
    cleaned_query = query
    for word in ["weight loss", "weight gain", "beginner", "advanced", "intermediate", "easy"]:
        cleaned_query = cleaned_query.replace(word, "")
    
    return cleaned_query.strip(), goal, level

def recommend_yoga_query(query,data, top_k=5):
    
    # Extract filters
    user_input, goal, level = parse_query(query)
    
    # Call your main function
    return recommend_yoga(
        user_input=user_input,
        data=data,
        top_k=top_k,
        level=level if level else 1,
        goal=goal
    )



# -------------------------------
# Contraindication Filter (FIXED)
# -------------------------------
def filter_contraindications(df, user_input):
    user_input = user_input.lower()
    
    risk_keywords = ["back", "neck", "knee", "bp", "heart", "sciatica", "disc"]
    active_risks = [word for word in risk_keywords if word in user_input]
    
    safe_indices = []
    
    for i, row in df.iterrows():
        contra = str(row["Contraindications"]).lower()
        
        if any(risk in contra for risk in active_risks):
            continue
        
        safe_indices.append(i)
    
    return df.loc[safe_indices]


# -------------------------------
# Level Filter
# -------------------------------
def filter_level(df, max_level=1):
    return df[df["Level"] <= max_level]


# -------------------------------
# Weight Goal Filter
# -------------------------------
def filter_weight_goal(df, goal=None):
    if goal is None:
        return df
    return df[df["Weight Goal Alignment"] == goal]


# -------------------------------
# FINAL RECOMMENDER
# -------------------------------
def recommend_yoga(user_input, data,top_k=5, level=1, goal=None):
    
    tfidf_vectorizer,tfidf_matrix,model,bert_embeddings = hybrid_embeddings(data)
    # Step 1: Apply filters
    filtered_data = filter_contraindications(data, user_input)
    filtered_data = filter_level(filtered_data, level)
    filtered_data = filter_weight_goal(filtered_data, goal)
    
    # Fallback if too small
    if len(filtered_data) < top_k:
        filtered_data = data
    
    indices = filtered_data.index.tolist()
    
    # -------- TF-IDF --------
    user_tfidf = tfidf_vectorizer.transform([user_input])
    tfidf_scores = cosine_similarity(user_tfidf, tfidf_matrix[indices]).flatten()
    
    # -------- Sentence Transformer --------
    user_bert = model.encode(user_input, convert_to_tensor=True)
    bert_scores = util.cos_sim(user_bert, bert_embeddings[indices])[0].cpu().numpy()
    
    # -------- Combine Scores --------
    final_scores = 0.4 * tfidf_scores + 0.6 * bert_scores
    
    # -------- Top Results --------
    top_indices_local = np.argsort(final_scores)[-top_k:][::-1]
    top_indices = [indices[i] for i in top_indices_local]
    
    results = data.loc[top_indices][["AName", "Benefits", "Level", "Weight Goal Alignment"]]
    results["score"] = final_scores[top_indices_local]
    
    return results