import streamlit as st
import tempfile
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

st.set_page_config(page_title="EDU HELPER", page_icon="AFRAR")
st.title("HI Buddy 🥸")

@st.cache_resource
def process_pdf(uploaded_file):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.getvalue())
        loader = PyPDFLoader(tmp.name)
        docs = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = text_splitter.split_documents(docs)

    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=OllamaEmbeddings(model="llama3.2")
    )
    return vectorstore


with st.sidebar:
    st.header("1. Upload Study Material")
    file = st.file_uploader("Upload a PDF Textbook", type="pdf")
    if file:
        vectorstore = process_pdf(file)
        st.success("Textbook ready!")

if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(
        memory_key="chat_history", return_messages=True
    )

socratic_system_prompt = (
    "You are a Socratic Tutor. Never give the student the answer directly. "
    "Instead, look at the provided context and ask a guiding question that helps "
    "them find the answer. If they are wrong, gently guide them back. Use LaTeX for math."
)

llm = ChatOllama(model="llama3.2", temperature=0.5)

# 5. Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Hi Afrar What we are going to see tdy ???? "):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    if file:
        qa = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=vectorstore.as_retriever(),
            memory=st.session_state.memory
        )

        full_query = f"{socratic_system_prompt} \n\n Student Question: {prompt}"
        response = qa.invoke({"question": full_query})
        answer = response["answer"]
    else:
        answer = "Please upload a PDF first so I have something to teach you from!"

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)