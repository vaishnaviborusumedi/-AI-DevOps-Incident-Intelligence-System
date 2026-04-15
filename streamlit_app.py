import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="DevOps Incident Intelligence", layout="wide")

# -------------------------------
# Custom CSS
# -------------------------------
st.markdown("""
<style>
/* Background */
.main {
    background-color: #F9D779;
}

/* Title */
.title {
    text-align: center;
    font-size: 36px;
    font-weight: 600;
    color: #097C87;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #555;
    margin-bottom: 30px;
}

/* Section box */
.section {
    background-color: #A1CCA6;
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 20px;
}

/* Buttons */
.stButton>button {
    background-color: #097C87;
    color: white;
    border-radius: 6px;
    padding: 8px 14px;
}

/* Input */
.stTextInput>div>div>input {
    border: 2px solid #23CED9;
    border-radius: 6px;
}

/* Output boxes */
.result-box {
    background-color: #ffffff;
    padding: 15px;
    border-left: 5px solid #097C87;
    border-radius: 6px;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# Header
# -------------------------------
st.markdown('<div class="title">DevOps Incident Intelligence System</div>', unsafe_allow_html=True)

# -------------------------------
# Upload Section
# -------------------------------
st.markdown('<div class="section">', unsafe_allow_html=True)

st.subheader("Upload Documents")

uploaded_files = st.file_uploader(
    "Upload runbooks, postmortems, incident reports",
    accept_multiple_files=True
)

col1, col2 = st.columns(2)

with col1:
    if st.button("Upload Files"):
        if uploaded_files:
            files = [("files", (file.name, file.getvalue())) for file in uploaded_files]
            requests.post(f"{API_URL}/upload/", files=files)
            st.success("Upload successful")

with col2:
    if st.button("Build Knowledge Base"):
        requests.get(f"{API_URL}/embed/")
        st.success("Vector database created")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Tabs
# -------------------------------
tab1, tab2 = st.tabs(["Chat (RAG)", "Agent Analysis"])

# -------------------------------
# RAG Chat
# -------------------------------
with tab1:
    st.subheader("Query System")

    query = st.text_input("Enter your query", key="rag")

    if st.button("Run Query"):
        if query:
            with st.spinner("Generating response..."):
                response = requests.get(f"{API_URL}/chat/", params={"query": query})
                data = response.json()

                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write(data["answer"])
                st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Agent Chat
# -------------------------------
with tab2:
    st.subheader("Agent-Based RCA")

    query_agent = st.text_input("Enter your query", key="agent")

    if st.button("Run Analysis"):
        if query_agent:
            with st.spinner("Analyzing incidents..."):
                response = requests.get(f"{API_URL}/agent-chat/", params={"query": query_agent},timeout=60)
                data = response.json()

            st.markdown("Analysis")
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write(data["analysis"])
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("Root Cause Answer")
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write(data["answer"])
            st.markdown('</div>', unsafe_allow_html=True)
            st.write("Status Code:", response.status_code)