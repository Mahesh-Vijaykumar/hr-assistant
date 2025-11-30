import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from utils.vector_store import load_vector_store
from firebase_config import log_interaction

st.set_page_config(page_title="HR Assistant Agent", page_icon="👩‍💼")

@st.cache_resource
def get_retriever():
    vectordb = load_vector_store()
    return vectordb.as_retriever(search_kwargs={"k": 3})

@st.cache_resource
def get_qa_chain():
    llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
    retriever = get_retriever()
    
    # Create a prompt template
    template = """Use the following pieces of context to answer the question at the end.
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context: {context}

Question: {question}

Answer:"""
    prompt = ChatPromptTemplate.from_template(template)
    
    # Create the chain using LCEL
    chain = prompt | llm
    return retriever, chain

st.title("HR Assistant Agent")

retriever, qa_chain = get_qa_chain()

query = st.text_input("Ask me about HR policies, leave, benefits, etc.")

if query:
    with st.spinner("Thinking..."):
        # Retrieve relevant documents using invoke()
        docs = retriever.invoke(query)
        context = "\n\n".join([doc.page_content for doc in docs])
        
        # Invoke the chain
        response = qa_chain.invoke({"context": context, "question": query})
        answer = response.content if hasattr(response, 'content') else str(response)
    st.markdown(f"**Answer:** {answer}")
    log_interaction(query, answer)
