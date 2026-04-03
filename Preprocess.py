import pandas as pd
import nltk
from nltk.corpus import stopwords
import re
nltk.download('stopwords')

#data = pd.read_excel("/Users/salonisahal/Yoga_Buddy/Yoga Data.xlsx")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    
    words = text.split()
    stop_words = set(stopwords.words('english'))
    
 
    words = [word for word in words if word not in stop_words]
    
    return " ".join(words)

def data_preprocessing(path):
    data = pd.read_excel(path)

# 🔥 Weighted text (for TF-IDF)
    data["tfidf_text"] = (
    data["Targeted Physical Problems"].apply(clean_text) * 3 + " " +
    data["Targeted Mental Problems"].apply(clean_text) * 2 + " " +
    data["Benefits"].apply(clean_text) * 2 + " " +
    data["Description"].str.lower()
    )

# 🔥 Normal text (for Sentence Transformer)
    data["bert_text"] = (
    data["Targeted Physical Problems"] + " " +
    data["Targeted Mental Problems"] + " " +
    data["Benefits"] + " " +
    data["Description"]
    )

    return data