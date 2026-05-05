import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
import streamlit as st
from text_cleaner import clean_text, apply_stemming, apply_lemmatization, word_frequency

# Page config
st.set_page_config(page_title="Text Cleaner", page_icon="🧹", layout="wide")

# Title
st.title("🧹 Intelligent Text Cleaner")
st.markdown("Clean, process, and analyze your text easily.")

# Sidebar
st.sidebar.header("⚙️ Options")
show_stemming = st.sidebar.checkbox("Apply Stemming", value=True)
show_lemmatization = st.sidebar.checkbox("Apply Lemmatization", value=True)

# Input Section
st.subheader("📥 Input Text")

col1, col2 = st.columns(2)

with col1:
    text_input = st.text_area("Enter text manually:", height=200)

with col2:
    uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
    if uploaded_file is not None:
        text_input = uploaded_file.read().decode("utf-8")

# Process Button
if st.button("🚀 Process Text"):

    if text_input.strip() == "":
        st.warning("⚠️ Please enter or upload text.")
    else:
        # Processing
        cleaned_words = clean_text(text_input)
        freq = word_frequency(cleaned_words)

        # Optional features
        stemmed_words = apply_stemming(cleaned_words) if show_stemming else []
        lemmatized_words = apply_lemmatization(cleaned_words) if show_lemmatization else []

        # Stats
        st.subheader("📊 Summary")
        c1, c2, c3 = st.columns(3)

        c1.metric("Total Words", len(text_input.split()))
        c2.metric("After Cleaning", len(cleaned_words))
        c3.metric("Unique Words", len(freq))

        # Results
        st.subheader("🧾 Results")

        with st.expander("🔹 Cleaned Words"):
            st.write(cleaned_words)

        if show_stemming:
            with st.expander("🔹 Stemmed Words"):
                st.write(stemmed_words)

        if show_lemmatization:
            with st.expander("🔹 Lemmatized Words"):
                st.write(lemmatized_words)

        with st.expander("🔹 Word Frequency"):
            st.write(freq)

        # Download option
        st.subheader("⬇️ Download")

        cleaned_text = " ".join(cleaned_words)

        st.download_button(
            label="Download Cleaned Text",
            data=cleaned_text,
            file_name="cleaned_text.txt",
            mime="text/plain"
        )