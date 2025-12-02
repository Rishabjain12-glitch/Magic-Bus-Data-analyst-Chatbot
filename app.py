import streamlit as st
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
import tempfile
import os

# ---------------- UI CONFIG -----------------
st.set_page_config(page_title="RAG AI Business Chat", page_icon="🦾", layout="wide")
st.title("🦾 RAG AI Business Chat (Stable on Windows 8GB RAM)")

st.sidebar.header("📁 Upload Documents")
uploaded_files = st.sidebar.file_uploader(
    "Upload Excel, CSV, TXT, or PDF files",
    type=['csv', 'xlsx', 'xls', 'txt', 'pdf'],
    accept_multiple_files=True
)

model_name = st.sidebar.selectbox(
    "Ollama Model",
    options=["phi3", "tinyllama"],
    index=0
)

st.markdown("""
### ⚡ Fast & Stable RAG  
This version uses Ollama embeddings (NOT HuggingFace), which prevents torch errors 
and makes it stable on Windows CPU-only laptops.
""")

# ---------------- SAVE USER FILES -----------------
def save_uploaded_files(files):
    temp_dir = tempfile.mkdtemp()
    for f in files:
        with open(os.path.join(temp_dir, f.name), "wb") as out:
            out.write(f.read())
    return temp_dir

docs_dir = save_uploaded_files(uploaded_files) if uploaded_files else None

# ---------------- SETTINGS -----------------
Settings.chunk_size = 512
Settings.chunk_overlap = 40

# ---------------- OLLAMA EMBEDDING (NO TORCH) -----------------
embed_model = OllamaEmbedding(model_name="nomic-embed-text")

# ---------------- INDEX BUILDER -----------------
def build_index(folder):
    if not folder or not os.listdir(folder):
        return None, "Please upload at least one supported document."

    try:
        docs = SimpleDirectoryReader(
            input_dir=folder,
            required_exts=[".txt", ".csv", ".xlsx", ".xls", ".pdf"]
        ).load_data()

        index = VectorStoreIndex.from_documents(
            docs,
            embed_model=embed_model
        )
        return index, None

    except Exception as e:
        return None, f"Error loading documents: {e}"

index, error = build_index(docs_dir)
if error:
    st.error(error)
    st.stop()

# ---------------- QUERY ENGINE -----------------
llm = Ollama(model=model_name, request_timeout=60)

query_engine = index.as_query_engine(
    llm=llm,
    embed_model=embed_model,
    similarity_top_k=3
)

# ---------------- CHAT UI -----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

query = st.chat_input("Ask anything about your documents...")

if query:
    st.session_state.chat_history.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.spinner("Searching your docs..."):
        try:
            answer = query_engine.query(query)
            output = str(answer)
        except Exception as e:
            output = f"❌ Error: {e}"

    st.session_state.chat_history.append({"role": "assistant", "content": output})
    st.rerun()

# ---------------- CLEAR -----------------
st.markdown("---")
if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()
