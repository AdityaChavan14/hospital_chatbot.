import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Title
st.title("🏥 Hospital Chatbot")

# Load dataset
df = pd.read_csv("hospital_dataset.csv")

# TF-IDF setup
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["question"])

# Chatbot function
def chatbot(query):
    query = query.lower()

# Greeting (handle manually)
    if any(word in query for word in ["hi", "hello", "hey"]):
        return "Hello! Welcome to our hospital. How can I assist you today?"

    if "thank" in query:
        return "You're welcome! 😊"

    if "bye" in query:
        return "Goodbye! Take care."

    # 🤖 ML logic (TF-IDF)
    query_vec = vectorizer.transform([query])
    similarity = cosine_similarity(query_vec, X)

    score = similarity.max()       #confidence score
    index = similarity.argmax()

    # if low confidence - fallback
    if score < 0.3:
        return "Sorry, I couldn't understand that."

    return df["answer"][index]

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input
user_input = st.text_input("You:")

# Button
if st.button("Send") and user_input:
    response = chatbot(user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Bot", response))

# Display messages
for sender, msg in st.session_state.messages:
    st.write(f"**{sender}:** {msg}")