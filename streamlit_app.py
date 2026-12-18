"""Better Way Helper - a simple phone-friendly helper app for James.

What it does:
1. Chat box: type a question, the AI answers in plain, simple words.
2. Button that writes a Facebook selling post for Better Way Selling.
3. Button that writes a message to a local shop offering online setup.

The API key is read from Streamlit Secrets (GEMINI_API_KEY).
Never paste a real key into this file or into GitHub.
"""

import streamlit as st

# Make the text big and easy to read on a phone.
st.set_page_config(page_title="Better Way Helper", page_icon="🤝")
st.markdown(
    "<style>html, body, [class*='css'] { font-size: 20px; }</style>",
    unsafe_allow_html=True,
)

st.title("Better Way Helper")
st.write("Better Way Selling — Newnan, Georgia")


def ask_ai(prompt):
    """Send one prompt to Gemini and return the answer text."""
    try:
        import google.generativeai as genai
    except ImportError:
        return "The AI library is not installed yet. Check requirements.txt."

    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key:
        return (
            "No API key found. In Streamlit Cloud, open Settings, then "
            "Secrets, and add: GEMINI_API_KEY = \"your-key-here\""
        )

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as error:  # Show the problem plainly instead of crashing.
        return f"Something went wrong talking to the AI: {error}"


# --- 1. Chat box -----------------------------------------------------------
st.header("Ask a question")
question = st.text_area("Type your question here", height=120)
if st.button("Ask"):
    if question.strip():
        with st.spinner("Thinking..."):
            answer = ask_ai(
                "Answer in plain, simple words, short and clear. "
                f"Question: {question}"
            )
        st.write(answer)
    else:
        st.write("Type a question first.")

st.divider()

# --- 2. Facebook selling post ---------------------------------------------
st.header("Write a Facebook selling post")
item = st.text_input("What kind of items? (example: furniture and tools)")
if st.button("Write my selling post"):
    with st.spinner("Writing..."):
        post = ask_ai(
            "Write a short, friendly Facebook post for Better Way Selling "
            "in Newnan, Georgia. Offer to help neighbors sell "
            f"{item or 'items they no longer need'} online. "
            "Say there is no upfront cost and I only get paid a percentage "
            "when the item sells. Tell people to message me with photos. "
            "Plain, simple words. No hype, no promises about money."
        )
    st.text_area("Copy this post", post, height=220)

st.divider()

# --- 3. Message to a local shop -------------------------------------------
st.header("Write a message to a shop")
shop = st.text_input("Shop name")
if st.button("Write my shop message"):
    with st.spinner("Writing..."):
        message = ask_ai(
            "Write a short, polite message from James with Better Way "
            f"Selling in Newnan to a local shop called {shop or 'the shop'}. "
            "Offer to set them up online with a simple web page and first "
            "posts for $55.99 to start, then $20 a month only if they want "
            "ongoing posting. No long contract. Ask if they would like "
            "one set up. Plain, simple words."
        )
    st.text_area("Copy this message", message, height=220)
