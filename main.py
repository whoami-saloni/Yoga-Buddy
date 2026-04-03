from embedding import hybrid_embeddings
from recommend import recommend_yoga_query
from Preprocess import data_preprocessing

if __name__=="__main__":
    data = data_preprocessing("/Users/salonisahal/Yoga_Buddy/Yoga Data.xlsx")
    query = "neck pain neck stiffness spine stiffness"
    results = recommend_yoga_query(query,data)
    print(results)