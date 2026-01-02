# AI Learning Assistant (RAG)

A professional Retrieval-Augmented Generation (RAG) application that serves as an intelligent guide for Machine Learning. Built using **LangChain**, **OpenAI**, **Streamlit**, and **Docker**.

## 🚀 Key Features

- **🧠 Context-Aware Memory**: Remembers your conversation history, allowing for follow-up questions (e.g., "Give me an example of that").
- **🐳 Dockerized**: Fully containerized for easy deployment on any cloud platform (AWS, GCP, Azure).
- **⚙️ Advanced Controls**: Switch between GPT-3.5 and GPT-4, and adjust model creativity (Temperature) via the UI.
- **📚 Transparent Citations**: Shows exactly which documents were used to generate the answer.

## 🛠️ Tech Stack

- **LLM Orchestration**: LangChain
- **Vector Database**: ChromaDB
- **Frontend**: Streamlit
- **Containerization**: Docker
- **Model**: OpenAI GPT-3.5 / GPT-4

## 🏃‍♂️ How to Run

### Option A: Local Python (Development)

1.  **Clone & Setup**:
    ```bash
    git clone <your-repo-url>
    cd ml-guide-assistant
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Ingest Data** (Build Knowledge Base):
    ```bash
    export OPENAI_API_KEY="sk-..."
    python ingest.py
    ```

3.  **Run App**:
    ```bash
    streamlit run app.py
    ```

### Option B: Docker (Production / Deployment)

1.  **Build Image**:
    ```bash
    docker build -t ml-assistant .
    ```

2.  **Run Container**:
    ```bash
    docker run -p 8501:8501 -e OPENAI_API_KEY="sk-..." ml-assistant
    ```
    *Access the app at `http://localhost:8501`*

## 📂 Project Structure

- `app.py`: Streamlit application with Chat Interface and Memory logic.
- `ingest.py`: ETL pipeline for vectorizing documentation.
- `Dockerfile`: Configuration for container deployment.
- `chroma_db/`: Local vector storage.

## 🤝 Acknowledgements

- Content based on [Machine-Learning-Guide](https://github.com/mikeroyal/Machine-Learning-Guide).
