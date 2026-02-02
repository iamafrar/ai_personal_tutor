# 🎓 AI Tutor

A local, RAG-powered AI chatbot designed for education. This tutor uses the **Socratic Method** to guide students through their course materials without giving away the answers.

## ✨ Key Features
- **Zero Cost:** Powered by **Llama 3.2** via Ollama. No API keys required.
- **Privacy-First:** All data stays on your local machine. No PDF content is sent to the cloud.
- **Strict Grounding:** The AI is strictly limited to the uploaded PDF. It will NOT answer questions outside the scope of the provided material.
- **Socratic Pedagogy:** Instead of solving problems, the bot asks guiding questions to encourage critical thinking.

## 🛠️ Tech Stack
- **Framework:** [LangChain](https://www.langchain.com/)
- **LLM:** [Ollama](https://ollama.com/) (Llama 3.2)
- **Vector Database:** [ChromaDB](https://www.trychroma.com/)
- **UI:** [Streamlit](https://streamlit.io/)

## 🚀 Getting Started

### Prerequisites
1. Install [Ollama](https://ollama.com/).
2. Download the model:
   ```bash
   ollama pull llama3.2 
