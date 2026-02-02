# 🎓 AI Tutor

A local, RAG-powered AI chatbot designed for education. This tutor uses the **Socratic Method** to guide students through their course materials without giving away the answers.

## ✨ Key Features
- **Zero Cost:** Powered by **Llama 3.2** via Ollama. No API keys required.
- **Privacy-First:** All data stays on your local machine. No PDF content is sent to the cloud.
  
**Strict Grounding:** The AI is strictly limited to the uploaded PDF. It will NOT answer questions outside the scope of the provided material.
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


   <img width="1440" height="900" alt="Screenshot 2026-02-02 at 22 24 49" src="https://github.com/user-attachments/assets/684e007f-0943-417c-9522-3352174e848a" />

<img width="1440" height="900" alt="Screenshot 2026-02-02 at 22 26 08" src="https://github.com/user-attachments/assets/91776eb0-e967-483d-bf3c-7fc539342f82" />

<img width="1440" height="900" alt="Screenshot 2026-02-02 at 22 27 10" src="https://github.com/user-attachments/assets/52ecc805-9dee-4af0-a9b8-f585c2ae26c2" />
