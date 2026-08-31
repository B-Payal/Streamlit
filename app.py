# import streamlit as st

# st.title("🚀 My First AI App")

# st.write("Welcome! This is your first web app.")

# user_input = st.text_input("Enter something:")

# if st.button("Submit"):
#     st.write("You entered:", user_input)


# import streamlit as st
# from google import genai

# # Initialize client


# st.title("🤖 AI Study Assistant")

# st.write("Ask anything and get instant answers!")

# user_input = st.text_input("Enter your question:")

# if st.button("Generate Answer"):

#     if user_input:
#         with st.spinner("Thinking..."):
#             response = client.models.generate_content(
#                 model="gemini-2.5-flash-lite",
#                 contents=user_input
#             )

#         st.subheader("📌 Answer:")
#         st.write(response.text)

#     else:
#         st.warning("⚠️ Please enter a question!")




import os
from dotenv import load_dotenv
import streamlit as st
from google import genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key= api_key)

st.title("🔥 Smart AI Assistant")

st.write("Ask anything — AI responds in your style!")

user_input = st.text_input("Enter your question:")

tone = st.selectbox(
    "Choose response style:",
    ["Normal", "Funny", "Strict Teacher", "Motivational"]
)

if st.button("Generate"):

    if user_input:

        prompt = f"Answer this question in a {tone} style: {user_input}"

        with st.spinner("Generating response..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )

        st.success("Response generated!")
        st.write(response.text)

    else:
        st.warning("Please enter a question!")