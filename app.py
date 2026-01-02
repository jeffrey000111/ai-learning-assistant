import streamlit as st
import os
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

# Configuration
DB_DIR = "./chroma_db"

st.set_page_config(page_title="AI Learning Assistant", page_icon="🤖", layout="wide")

st.title("🤖 AI Learning Assistant")
st.markdown("Ask me anything about Machine Learning! (Based on [Machine-Learning-Guide](https://github.com/mikeroyal/Machine-Learning-Guide))")

# Sidebar for Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key Input
    api_key = st.text_input("OpenAI API Key", type="password", help="Required to access GPT models")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    
    st.markdown("---")
    
    # Model Selector
    model_name = st.selectbox(
        "Select Model",
        ["gpt-3.5-turbo", "gpt-4-turbo", "gpt-4o"],
        index=0,
        help="GPT-4 is smarter but slower and more expensive."
    )
    
    # Temperature Slider
    temperature = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.0, 0.1)
    
    st.markdown("---")
    
    # Clear Chat Button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")
    st.markdown("Built with 🦜🔗 LangChain & Streamlit")

# Check for Database
if not os.path.exists(DB_DIR):
    st.error("⚠️ Database not found. Please run `python ingest.py` first to build the knowledge base.")
    st.stop()

# Check for API Key
if "OPENAI_API_KEY" not in os.environ:
    st.warning("Please enter your OpenAI API Key in the sidebar to continue.")
    st.stop()

# Initialize Chain with Memory
@st.cache_resource(show_spinner=False)
def get_qa_chain(model_name, temperature):
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    llm = ChatOpenAI(model_name=model_name, temperature=temperature)
    
    # Memory for context
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer" 
    )
    
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        memory=memory,
        return_source_documents=True,
        verbose=False
    )
    return qa_chain

try:
    qa_chain = get_qa_chain(model_name, temperature)
except Exception as e:
    st.error(f"Error initializing application: {e}")
    st.stop()

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I'm your AI Learning Assistant. You can ask me about ML frameworks, tools, or specific algorithms."}]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("How do I start with PyTorch?"):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Answer
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Pass chat history explicitly if needed, but memory handles it mostly
                response = qa_chain.invoke({"question": prompt, "chat_history": st.session_state.chat_history})
                
                answer = response["answer"]
                sources = response["source_documents"]
                
                # Update chat history for next turn
                st.session_state.chat_history.append((prompt, answer))
                
                st.markdown(answer)
                
                # Display Sources in a nice expander
                if sources:
                    with st.expander("📚 View Source Documents"):
                        for i, doc in enumerate(sources):
                            source_name = doc.metadata.get('source', 'Unknown').split('/')[-1]
                            st.markdown(f"**Source {i+1}:** `{source_name}`")
                            st.caption(doc.page_content[:300] + "...")
                
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"An error occurred: {e}")
