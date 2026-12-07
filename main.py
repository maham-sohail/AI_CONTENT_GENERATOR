
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Check API key
if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# Connect to Groq
client = Groq(api_key=api_key)


# Function to create reusable prompt
def create_prompt(content_type, topic, tone, audience, length):

    prompt = f"""
    You are a professional content writer.

    Create a {content_type} about {topic}.

    Tone: {tone}
    Target audience: {audience}
    Length: {length}

    Make the content engaging, clear and informative.
    """

    return prompt


# Function to generate AI content
def generate_content(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# Streamlit application interface

st.title("AI Content Generator")

st.write(
    "Generate creative content using artificial intelligence."
)


# Content type selection
content_type = st.selectbox(
    "Choose content type",
    [
        "Blog Post",
        "Instagram Caption",
        "Email",
        "Product Description"
    ]
)


# Topic input
topic = st.text_input("Enter your topic")


# Tone selection
tone = st.selectbox(
    "Choose tone",
    [
        "Professional",
        "Friendly",
        "Casual",
        "Creative"
    ]
)


# Target audience input
audience = st.text_input(
    "Target audience",
    "Beginners"
)


# Content length selection
length = st.selectbox(
    "Choose content length",
    [
        "Short",
        "Medium",
        "Long"
    ]
)


# Generate content button
if st.button("Generate Content"):

    if topic.strip():

        # Create prompt using user inputs
        prompt = create_prompt(
            content_type,
            topic,
            tone,
            audience,
            length
        )

        # Generate AI response
        try:

            with st.spinner("Generating content..."):

                result = generate_content(prompt)

            # Display generated content
            st.subheader("Generated Content")

            # Copy button is built into this code block
            st.code(result, language=None)

        except Exception as e:

            st.error(f"Something went wrong: {e}")

    else:

        st.warning("Please enter a topic.")
