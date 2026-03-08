import streamlit as st
from transformers import pipeline
import json
import os

st.set_page_config(page_title="PromptIQ", layout="wide")

st.title("🤖 PromptIQ - Free AI Prompt Optimizer")

# ========================
# Load AI Model
# ========================

@st.cache_resource
def load_model():
    return pipeline("text-generation", model="google/flan-t5-small")

generator = load_model()

def generate_text(prompt):
    result = generator(prompt, max_length=200)
    return result[0]["generated_text"]

# ========================
# Prompt Tools
# ========================

def analyze_prompt(prompt):
    return generate_text(f"Analyze this AI prompt and suggest improvements: {prompt}")

def expand_prompt(prompt):
    return generate_text(f"Expand this prompt with more context and detail: {prompt}")

def rewrite_prompt(prompt, style):
    return generate_text(f"Rewrite this prompt in a {style} style: {prompt}")

def generate_variations(prompt, n):
    variations = []
    for i in range(n):
        v = generate_text(f"Create another version of this prompt: {prompt}")
        variations.append(v)
    return variations

def score_prompt(prompt):
    return generate_text(f"Rate this prompt from 1-10 and explain why: {prompt}")

# ========================
# Save + History
# ========================

FILE = "saved_prompts.json"

def load_history():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_prompt(prompt):

    data = load_history()
    data.append(prompt)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

# ========================
# Prompt Templates
# ========================

templates = {
    "Blog Post": "Write a detailed blog post about:",
    "YouTube Script": "Write a YouTube script about:",
    "Marketing Copy": "Create persuasive marketing copy for:",
    "Startup Idea": "Generate a startup idea solving:",
    "Product Description": "Write an ecommerce product description for:"
}

st.sidebar.title("📚 Prompt Templates")

template_choice = st.sidebar.selectbox(
    "Choose template",
    ["None"] + list(templates.keys())
)

if template_choice != "None":
    prompt = st.text_area("Prompt", templates[template_choice])
else:
    prompt = st.text_area("Enter your prompt")

# ========================
# Options
# ========================

col1, col2 = st.columns(2)

with col1:
    style = st.selectbox("Rewrite Style", ["concise", "creative", "informative"])

with col2:
    variations = st.slider("Variations", 1, 5, 3)

# ========================
# Optimize Button
# ========================

if st.button("🚀 Optimize Prompt"):

    if prompt.strip() == "":
        st.warning("Please enter a prompt")
    else:

        st.subheader("📝 Prompt Analysis")
        analysis = analyze_prompt(prompt)
        st.write(analysis)

        st.subheader("✨ Expanded Prompt")
        expanded = expand_prompt(prompt)
        st.code(expanded)

        if st.button("📋 Copy Expanded"):
            st.write("Copy the text above")

        st.subheader("✏️ Rewritten Prompt")
        rewritten = rewrite_prompt(prompt, style)
        st.code(rewritten)

        st.subheader("🔀 Variations")

        vars = generate_variations(prompt, variations)

        for i, v in enumerate(vars, 1):
            st.code(v)

        st.subheader("📊 Prompt Score")
        score = score_prompt(prompt)
        st.write(score)

        if st.button("💾 Save Prompt"):
            save_prompt(expanded)
            st.success("Saved!")

# ========================
# History Dashboard
# ========================

st.sidebar.title("📜 Prompt History")

history = load_history()

if history:
    for h in history[-5:]:
        st.sidebar.code(h)
else:
    st.sidebar.write("No saved prompts yet")