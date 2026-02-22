"""Ask My AI Clone — Streamlit Chatbot Interface."""
import streamlit as st
from config import SYSTEM_PROMPT, PAPER_METADATA, CHAT_MODEL, TEMPERATURE, TOP_K, CHROMA_PERSIST_DIR

# --- Page Config ---
st.set_page_config(
    page_title="Ask My AI Clone — Prof. Milan Joshi",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
.main-header {text-align: center; padding: 1rem;}
.paper-card {background: #1a1a2e; padding: 12px; border-radius: 8px; margin: 6px 0; border-left: 3px solid #6C63FF;}
.paper-title {color: #e0e0e0; font-size: 0.85rem; font-weight: bold;}
.paper-meta {color: #888; font-size: 0.75rem;}
.citation-box {background: #0d1117; padding: 10px; border-radius: 6px; border-left: 3px solid #58a6ff; margin: 8px 0;}
</style>
""", unsafe_allow_html=True)

# --- Sidebar: Paper Browser ---
with st.sidebar:
    st.markdown("## 📚 Knowledge Base")
    st.markdown(f"**{len(PAPER_METADATA)} papers indexed**")
    st.divider()

    # Topic filter
    all_topics = sorted(set(t for p in PAPER_METADATA for t in p["topics"]))
    selected_topic = st.selectbox("Filter by topic:", ["All"] + all_topics)

    # Paper list
    for paper in PAPER_METADATA:
        if selected_topic == "All" or selected_topic in paper["topics"]:
            with st.container():
                doi_link = f"[DOI](https://doi.org/{paper['doi']})" if "doi" in paper else ""
                st.markdown(f"""
                <div class="paper-card">
                    <div class="paper-title">#{paper['id']}. {paper['title']}</div>
                    <div class="paper-meta">{paper['journal']} ({paper['year']}) {doi_link}</div>
                </div>
                """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### 🔧 Settings")
    temperature = st.slider("Creativity", 0.0, 1.0, TEMPERATURE, 0.1)
    top_k = st.slider("Context chunks", 1, 10, TOP_K)

# --- Main Chat Interface ---
st.markdown("<div class='main-header'>", unsafe_allow_html=True)
st.title("🤖 Ask My AI Clone")
st.markdown("*Chat with an AI trained on 15+ research publications by Prof. Milan Amrut Joshi*")
st.markdown("</div>", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm an AI clone of Prof. Milan Joshi. Ask me anything about Topological Data Analysis, Multi-Objective Optimization, Machine Learning, or my published research. I can cite specific papers to support my answers! 📚"}
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about my research..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching papers..."):
            try:
                # --- RAG Pipeline ---
                # 1. Load vector store
                from langchain_community.vectorstores import Chroma
                from langchain_openai import OpenAIEmbeddings, ChatOpenAI
                from langchain.chains import RetrievalQA
                import os

                embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
                vectorstore = Chroma(
                    persist_directory=CHROMA_PERSIST_DIR,
                    embedding_function=embeddings
                )

                # 2. Retrieve relevant chunks
                retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
                docs = retriever.invoke(prompt)

                # 3. Build context
                context = "\n\n---\n\n".join([
                    f"[Source: {doc.metadata.get('source', 'Unknown')}]\n{doc.page_content}"
                    for doc in docs
                ])

                # 4. Generate response
                llm = ChatOpenAI(model=CHAT_MODEL, temperature=temperature)
                system_msg = SYSTEM_PROMPT.format(context=context)

                from langchain.schema import SystemMessage, HumanMessage
                response = llm.invoke([
                    SystemMessage(content=system_msg),
                    HumanMessage(content=prompt)
                ])

                answer = response.content

                # 5. Display with citations
                st.markdown(answer)

                # Show source documents
                if docs:
                    with st.expander("📄 Source Documents"):
                        for i, doc in enumerate(docs):
                            source = doc.metadata.get("source", "Unknown")
                            st.markdown(f"""
                            <div class="citation-box">
                                <strong>Chunk {i+1}</strong> from <em>{source}</em><br/>
                                <small>{doc.page_content[:200]}...</small>
                            </div>
                            """, unsafe_allow_html=True)

            except Exception as e:
                answer = f"⚠️ To use this chatbot, you need to:\n\n1. Add your OpenAI API key to `.env`\n2. Place PDF papers in `papers/`\n3. Run `python scripts/index_papers.py`\n\nError: {str(e)}"
                st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

# --- Footer ---
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.8rem;">
    <p>Built with ❤️ by <a href="https://github.com/mlnjsh">Prof. Milan Amrut Joshi</a> |
    <a href="https://github.com/mlnjsh/ask-my-ai-clone">GitHub</a> |
    Powered by RAG + GPT-4o</p>
</div>
""", unsafe_allow_html=True)
