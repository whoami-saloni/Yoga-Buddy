import streamlit as st
from Preprocess import data_preprocessing
from embedding import hybrid_embeddings
from recommend import recommend_yoga_query

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Yoga Recommender 🧘", layout="centered")

st.title("🧘 Yoga Recommendation System")
st.write("Get personalized yoga poses based on your condition")

# -------------------------------
# LOAD DATA (CACHE for speed)
# -------------------------------
@st.cache_data
def load_data():
    data = data_preprocessing("/Users/salonisahal/Yoga_Buddy/Yoga Data.xlsx")
    return data



# -------------------------------
# USER INPUT
# -------------------------------
query = st.text_input(
    "Enter your problem",
    placeholder="e.g., neck pain, stress relief, back pain for weight loss beginner"
)
import requests

def get_youtube_video(query):
    
    API_KEY = "AIzaSyBZ9nDKnakBJseC8YSFHbWZI5Lvzd4sLZI"
    
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={query}&key={API_KEY}&maxResults=1"
    
    res = requests.get(url).json()
    
    if "items" in res and len(res["items"]) > 0:
        item = res["items"][0]
        video_id = item["id"]["videoId"]
        # Fetch the high-resolution thumbnail
        thumbnail_url = item["snippet"]["thumbnails"]["high"]["url"]
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        return video_url, thumbnail_url
    
    return None, None
# -------------------------------
# BUTTON ACTION
# -------------------------------
if st.button("Recommend"):
    
    if query.strip() == "":
        st.warning("Please enter a query")
    else:
        results = recommend_yoga_query(
            query,
            data=load_data(),
            top_k=5
        )
        
        if results is None or len(results) == 0:
            st.error("No suitable yoga poses found.")
        else:
            st.success("Recommended Yoga Poses:")
            # Create a list of columns based on the number of results
            cols = st.columns(len(results))
    
    # Use zip to iterate through columns and dataframe rows simultaneously
            for i, (_, row) in enumerate(results.iterrows()):
             with cols[i]:
                query1 = f"{row['AName']} +yoga tutorials"
                video_url, thumbnail_url = get_youtube_video(query1) # Updated call
                st.subheader(row["AName"])
    
                if thumbnail_url and video_url:
        # Wrapping the image in an <a> tag to make it a clickable link
                    clickable_image_html = f"""
                        <a href="{video_url}" target="_blank">
                        <img src="{thumbnail_url}" style="width:100%; border-radius:10px; transition: 0.3s;" 
                        onmouseover="this.style.opacity='0.8'" onmouseout="this.style.opacity='1'">
                        </a>
                        """
                    st.markdown(clickable_image_html, unsafe_allow_html=True)
    # ... rest of your code ...
                st.markdown("---")