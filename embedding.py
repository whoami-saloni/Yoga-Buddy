from sklearn.feature_extraction.text import TfidfVectorizer
from sentence_transformers import SentenceTransformer, util


def hybrid_embeddings(data):
  tfidf_vectorizer = TfidfVectorizer()
  tfidf_matrix = tfidf_vectorizer.fit_transform(data["tfidf_text"])

  model = SentenceTransformer('all-MiniLM-L6-v2')

  bert_embeddings = model.encode(
    data["bert_text"].tolist(),
    convert_to_tensor=True
  )
  return tfidf_vectorizer,tfidf_matrix,model,bert_embeddings