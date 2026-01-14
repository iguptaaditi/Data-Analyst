import os
import streamlit as st
import pandas as pd
import pytesseract
import matplotlib.pyplot as plt
import seaborn as sns
from PyPDF2 import PdfReader
from docx import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from PIL import Image

# Load API Key
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Generative AI
import google.generativeai as genai
genai.configure(api_key=API_KEY)


def extract_text_from_file(uploaded_file):
    """Extract text from various file formats."""
    text = ""
    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "pdf":
        pdf_reader = PdfReader(uploaded_file)
        for page in pdf_reader.pages:
            text += page.extract_text()
    
    elif file_type == "docx":
        doc = Document(uploaded_file)
        text = "\n".join([para.text for para in doc.paragraphs])
    
    elif file_type == "txt":
        text = uploaded_file.read().decode("utf-8")
    
    elif file_type in ["csv", "xlsx"]:
        df = pd.read_csv(uploaded_file) if file_type == "csv" else pd.read_excel(uploaded_file)
        text = df.to_string()

    elif file_type in ["png", "jpg", "jpeg"]:
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)

    return text


def get_text_chunks(text):
    """Split extracted text into manageable chunks for embedding."""
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    return text_splitter.split_text(text)


def get_vector_store(text_chunks):
    """Generate vector store from text chunks."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")


def get_conversational_chain():
    """Create a conversational chain using Gemini LLM."""
    prompt_template = """
    Answer the question as detailed as possible from the provided context. If the answer is not available,
    just say 'answer is not available in the context'. Do not guess.\n\n
    Context:\n {context}\n
    Question:\n {question}\n
    Answer:
    """
    model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.3)
    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    return load_qa_chain(model, chain_type="stuff", prompt=prompt)


def user_input(user_question):
    """Process user question, retrieve relevant text, and generate an answer."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    docs = new_db.similarity_search(user_question)
    
    chain = get_conversational_chain()
    response = chain({"input_documents": docs, "question": user_question}, return_only_outputs=True)

    st.write("Reply: ", response["output_text"])


def create_visualization(data):
    """Generate and display a simple visualization based on structured data."""
    df = pd.read_csv(data) if data.name.endswith(".csv") else pd.read_excel(data)

    st.subheader("Data Preview")
    st.write(df.head())

    st.subheader("Visualization")
    fig, ax = plt.subplots()
    sns.histplot(df.iloc[:, 0], kde=True, ax=ax)
    st.pyplot(fig)


def main():
    """Main function to run the Streamlit app."""
    st.set_page_config(page_title="Data Analyst Agent")
    st.header("Data Analyst Agent")

    user_question = st.text_input("Ask a question about your document:")

    if user_question:
        user_input(user_question)

    with st.sidebar:
        st.title("Upload Files")
        uploaded_files = st.file_uploader("Upload documents (.docx, .txt, .csv, .xlsx, .pdf, images)", accept_multiple_files=True)

        if st.button("Process Files"):
            with st.spinner("Processing..."):
                all_text = ""
                for file in uploaded_files:
                    all_text += extract_text_from_file(file)
                
                text_chunks = get_text_chunks(all_text)
                get_vector_store(text_chunks)
                st.success("Processing Complete")

        if uploaded_files:
            st.subheader("Generate Visualization")
            selected_file = st.selectbox("Choose a file to visualize", uploaded_files)
            if st.button("Create Graph"):
                create_visualization(selected_file)


if __name__ == "__main__":
    main()
