import os
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate

# Setup paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = os.path.join(BASE_DIR, 'chroma_db')

def get_qa_chain():
    # 1. Initialize LLM
    llm = ChatGroq(
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile"
    )

    # 2. Load Vector DB
    embeddings = HuggingFaceBgeEmbeddings(
        model_name='BAAI/bge-small-en-v1.5', 
        encode_kwargs={'normalize_embeddings': True}
    )
    
    vector_db = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)

    # 3. Setup Memory
    # This keeps track of the conversation so the bot remembers context
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    # 4. Define Prompt
    prompt_template = """ You are a compassionate mental health chatbot. 
    Use the following pieces of context to answer the user's question.
    {context}
    User: {question}
    Chatbot: """
    QA_PROMPT = PromptTemplate(template=prompt_template, input_variables=['context', 'question'])

    # 5. Setup Conversational Chain
    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vector_db.as_retriever(),
        memory=memory,
        combine_docs_chain_kwargs={"prompt": QA_PROMPT}
    )

# Initialize once globally
qa_chain = get_qa_chain()