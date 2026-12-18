
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Text Content Summarizer",
    page_icon="📝"
)

st.title("AI Text Content Summarizer")
st.write("Upload a TXT file or enter text to generate a summary.")

api_key = os.getenv("GROQ_API_KEY")

# Text input
text = st.text_area("Enter your text here:", height=200)

# TXT file upload
uploaded_file = st.file_uploader(
    "Or upload a TXT file",
    type=["txt"]
)

if uploaded_file is not None:
    file_text = uploaded_file.read().decode("utf-8")
    st.success("TXT file uploaded successfully!")
    st.text_area(
        "Uploaded File Content",
        value=file_text,
        height=150
    )
else:
    file_text = ""

# Summarize button
if st.button("Summarize"):

    if not api_key or api_key == "your_groq_api_key_here":
        st.error("Add your Groq API key to the .env file.")

    else:
        final_text = file_text if uploaded_file else text

        if not final_text.strip():
            st.warning("Please enter text or upload a TXT file.")

        else:
            try:
                client = Groq(api_key=api_key)

                with st.spinner("Generating summary..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": "Summarize the given text in simple, clear language. Use bullet points when helpful."
                            },
                            {
                                "role": "user",
                                "content": final_text
                            }
                        ],
                        temperature=0.3
                    )

                summary = response.choices[0].message.content

                st.subheader("Summary")
                st.write(summary)

            except Exception as error:
                st.error(f"Could not generate summary: {error}")
