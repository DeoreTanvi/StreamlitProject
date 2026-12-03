<div id="top" align="center">

<img src="./assets/hero-banner.svg" alt="Dec-Training Animated Banner" width="100%" />

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interactive_UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Orchestration-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)
[![Model](https://img.shields.io/badge/Model-llama3.2-a855f7?style=for-the-badge)](https://ollama.com/library/llama3.2)
[![Repo Size](https://img.shields.io/github/repo-size/SARTHAKSONAWANE01/Dec-Training?style=for-the-badge&color=22c55e)](https://github.com/SARTHAKSONAWANE01/Dec-Training)
[![Last Commit](https://img.shields.io/github/last-commit/SARTHAKSONAWANE01/Dec-Training?style=for-the-badge&color=38bdf8)](https://github.com/SARTHAKSONAWANE01/Dec-Training/commits)

<br/>

**[Projects](#projects)** • **[Architecture](#architecture)** • **[Quick Start](#quick-start)** • **[Repo Map](#repository-structure)** • **[Streamlit Lab](#interactive-streamlit-reference)** • **[FAQ](#troubleshooting--faq)**

</div>

---

## Overview

`Dec-Training` is a hands-on AI & Streamlit engineering sandbox featuring **live-streaming local LLM chat**, **interactive data & form widgets**, and **LangChain document ingestion** for Retrieval-Augmented Generation (RAG).

> **100% Local & Private** — runs completely on your machine using `Ollama` (`127.0.0.1:11434`) and `llama3.2`, with zero external API keys required.

---

## Projects

<div align="center">
  <img src="./assets/project-cards.svg" alt="Animated Project Modules Showcase" width="100%" />
</div>

<br/>

<details open>
<summary><b>1. <code>app.py</code> — Streaming Ollama Chatbot (Port <code>8502</code>)</b></summary>

A ChatGPT-style conversational interface powered by [`apps/app.py`](./apps/app.py) (`Streamlit` + `langchain-ollama`).

| Feature | Implementation |
|---|---|
| **Model Selector** | Sidebar `st.text_input("Ollama Model", value="llama3.2")` |
| **Creativity Control** | Sidebar `st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)` |
| **Chat Memory** | `st.session_state.messages` mapped to `HumanMessage` / `AIMessage` |
| **Token Streaming** | `st.write_stream(chunk.content for chunk in llm.stream(history))` |
| **Reset Conversation** | **Clear Chat** button clears state & triggers `st.rerun()` |

```bash
./myenv/bin/streamlit run apps/app.py --server.port 8502
```

</details>

<details>
<summary><b>2. <code>streamlitcontrols.py</code> — Interactive Streamlit Controls Lab (Port <code>8501</code>)</b></summary>

A compact playground in [`streamlitcontrols.py`](./apps/streamlitcontrols.py) demonstrating reactive Streamlit UI primitives:

- **Greeting Trigger:** `st.text_input("Enter your name:")` paired with `st.button("Greet")`.
- **Live CSV Inspector:** `st.file_uploader("upload a csv", type="csv")` parsed into a `pandas` DataFrame (`pd.read_csv`).
- **View Switcher:** `st.radio("Choose view", ["Show Chart", "Show Table"])` conditional layout.
- **Batched Form:** `st.form("user_form")` with `st.form_submit_button("Submit")` and `st.success(...)`.

```bash
./myenv/bin/streamlit run apps/streamlitcontrols.py --server.port 8501
```

</details>

<details>
<summary><b>3. <code>rag/text/cppData.ipynb</code> &amp; <code>rag/text/CppData.txt</code> — LangChain RAG Document Loader</b></summary>

Jupyter notebook [`cppData.ipynb`](./rag/text/cppData.ipynb) demonstrating document ingestion from [`CppData.txt`](./rag/text/CppData.txt):

```python
from langchain_community.document_loaders import TextLoader

loader = TextLoader("CppData.txt", encoding="utf-8")
text_documents = loader.load()
print(text_documents[0])
```

Paired with vector/embedding libraries in [`requirements.txt`](./requirements.txt) (`langchain-text-splitters`, `faiss-cpu`, `sentence-transformers`) for downstream chunking and semantic retrieval.

</details>

---

## Architecture

<div align="center">
  <img src="./assets/architecture-flow.svg" alt="Animated Bidirectional Streaming Architecture Flow" width="100%" />
</div>

<details>
<summary><b>Interactive Sequence Diagram (Click to expand)</b></summary>

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Streamlit UI (app.py)
    participant State as st.session_state
    participant LC as LangChain (ChatOllama)
    participant Ollama as Ollama Server (:11434)

    User->>UI: Type prompt in st.chat_input()
    UI->>State: Append Human message
    UI->>LC: llm.stream(history)
    LC->>Ollama: POST /api/chat (model: llama3.2)
    loop Token Streaming
        Ollama-->>LC: Stream chunk
        LC-->>UI: Yield chunk.content
        UI-->>User: Live render via st.write_stream()
    end
    UI->>State: Save Assistant response
```

</details>

---

## Quick Start

<div align="center">
  <img src="./assets/terminal-demo.svg" alt="Animated Terminal Quick Start" width="100%" />
</div>

<br/>

Interactive setup checklist:

- [ ] **1. Activate environment & install dependencies** (from [`requirements.txt`](./requirements.txt)):
  ```bash
  source myenv/bin/activate
  pip install -r requirements.txt
  ```
- [ ] **2. Install & start Ollama, then pull `llama3.2`:**
  ```bash
  brew install ollama
  ollama serve
  ollama pull llama3.2
  ```
- [ ] **3. Run the Streamlit apps:**
  ```bash
  ./myenv/bin/streamlit run apps/streamlitcontrols.py --server.port 8501
  ./myenv/bin/streamlit run apps/app.py --server.port 8502
  ```

---

## Repository Structure

<details>
<summary><b>Click to expand project file tree</b></summary>

```text
Dec-Training/
├── assets/
│   ├── hero-banner.svg          # Animated typing gradient banner
│   ├── project-cards.svg        # Animated 3-card module showcase
│   ├── architecture-flow.svg    # Bidirectional streaming flow diagram
│   ├── terminal-demo.svg        # Animated zsh launch demo
│   └── wave-footer.svg          # Morphing gradient wave footer
├── apps/
│   ├── app.py                   # Streaming Ollama + LangChain chatbot
│   └── streamlitcontrols.py     # Interactive Streamlit widgets & CSV lab
├── rag/
│   ├── text/
│   │   ├── cppData.ipynb        # LangChain TextLoader RAG notebook
│   │   └── CppData.txt          # C++ knowledge-base corpus
│   └── pdf/
│       ├── pdfdata.ipynb        # LangChain PyPDFLoader RAG notebook
│       ├── AYN.pdf              # Attention Is All You Need PDF
│       └── sample.pdf           # Sample multi-page PDF
├── requirements.txt             # Project Python dependencies
└── README.md                    # Interactive animated documentation
```

</details>

---

## Interactive Streamlit Reference

<details>
<summary><b>Widgets &amp; User Input</b></summary>

- **Text Input:** `st.text_input("Enter your name")`
- **Slider:** `st.slider("Select a value", 0, 100, 50)`
- **Checkbox:** `st.checkbox("Enable feature")`
- **Selectbox:** `st.selectbox("Choose an option", ["A", "B", "C"])`
- **Radio:** `st.radio("Choose view", ["Show Chart", "Show Table"])`
- **Button:** `st.button("Submit")`

</details>

<details>
<summary><b>Displaying Data &amp; Charts</b></summary>

```python
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "col1": [1, 2, 3],
    "col2": ["A", "B", "C"],
})

st.dataframe(df)
st.line_chart([1, 2, 3, 4])
st.bar_chart({"a": [1, 2, 3], "b": [4, 5, 6]})
```

</details>

<details>
<summary><b>Layouts, Forms &amp; Session State</b></summary>

```python
import streamlit as st

col1, col2 = st.columns(2)
with col1:
    st.header("Column 1")
with col2:
    st.header("Column 2")

with st.form("my_form"):
    username = st.text_input("Username")
    submitted = st.form_submit_button("Submit")
if submitted:
    st.success(f"Welcome, {username}!")

if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("Increment"):
    st.session_state.count += 1
st.write("Count:", st.session_state.count)
```

</details>

<details>
<summary><b>Widget Quick-Lookup Table</b></summary>

| Widget / Feature | Description |
|---|---|
| `st.title` / `st.header` | App title and section headers |
| `st.write` / `st.write_stream` | General display & token streaming |
| `st.chat_input` / `st.chat_message` | Chat UI components |
| `st.text_input` / `st.slider` | Text entry and numeric sliders |
| `st.radio` / `st.selectbox` | Single-choice selectors |
| `st.file_uploader` | Upload CSV/files into memory |
| `st.form` | Batched form submission |
| `st.session_state` | Persist state across reruns |

</details>

---

## Troubleshooting & FAQ

<details>
<summary><b><code>Error connecting to Ollama: [Errno 61] Connection refused</code></b></summary>

Ollama is not running on port `11434`. Start the server first:
```bash
ollama serve
```
</details>

<details>
<summary><b><code>404 model not found</code> when sending a chat message</b></summary>

Make sure the model typed in the sidebar (`Ollama Model`) is pulled locally:
```bash
ollama list
ollama pull llama3.2
```
</details>

<details>
<summary><b>Streamlit opens on port <code>8502</code> instead of <code>8501</code></b></summary>

Port `8501` is already occupied by another Streamlit instance (for example [`streamlitcontrols.py`](./apps/streamlitcontrols.py)), so Streamlit automatically binds the next free port (`8502`). Pass `--server.port <PORT>` to pick a specific port.

</details>

---

## Tech Stack

| Layer | Tools |
|---|---|
| **Frontend UI** | `streamlit`, `pandas` |
| **LLM Orchestration** | `langchain`, `langchain-community`, `langchain-ollama`, `langchain-text-splitters` |
| **Local Inference** | `ollama` (`llama3.2`) |
| **Embeddings & Vector Store** | `sentence-transformers`, `faiss-cpu`, `langchain-huggingface` |

---

<div align="center">

Built with **Streamlit**, **LangChain**, and **Ollama** • [Official Streamlit Docs](https://docs.streamlit.io/) • [Back to Top ⬆](#top)

<img src="./assets/wave-footer.svg" alt="Animated Wave Footer" width="100%" />

</div>
