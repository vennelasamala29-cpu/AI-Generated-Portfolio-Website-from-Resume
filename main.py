import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
import zipfile

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("gemini")

st.set_page_config(page_title="AI Website Creation", page_icon="🤖")
st.title("AI Automation Website Creation")

prompt = st.text_area("Write about your website")

if st.button("Generate"):

    # Create message list
    message = [
        ("system", """You are an expert web developer specializing in modern portfolio websites.
Your task is to create a **personal portfolio website** based on the user's description.

The website should include:
- Home / About Me section
- Skills / Expertise section
- Projects / Work showcase
- Contact form

Generate **responsive HTML, CSS, and JavaScript** code.
The output should strictly follow this format:

--html--
[HTML code here]
--html--

--css--
[CSS code here]
--css--

--js--
[JavaScript code here]
--js--

Do not include any explanation or extra text. Only provide the code inside the specified sections.
""")

    ]

    message.append(("user", prompt))

    # Correct model name
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    response = model.invoke(message)

    # Extract content sections safely
    html_code = response.content.split("--html--")[1].strip()
    css_code = response.content.split("--css--")[1].strip()
    js_code = response.content.split("--js--")[1].strip()

    # Save files
    with open("index.html", "w") as f:
        f.write(html_code)

    with open("style.css", "w") as f:
        f.write(css_code)

    with open("script.js", "w") as f:
        f.write(js_code)

    # Create ZIP
    with zipfile.ZipFile("website.zip", "w") as zipf:
        zipf.write("index.html")
        zipf.write("style.css")
        zipf.write("script.js")

    # Download button
    st.download_button(
        "Click to download your website",
        data=open("website.zip", "rb"),
        file_name="website.zip"
    )

    st.success("Website generated successfully!")