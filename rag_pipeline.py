
# Imports

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline

from transformers import pipeline

# 1. Load Documents

loader = TextLoader("data/sample.txt", encoding="utf-8")
documents = loader.load()

# 2. Split Text

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
docs = splitter.split_documents(documents)


# 3. Embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Vector Store

db = FAISS.from_documents(docs, embeddings)


# 5. Retriever

retriever = db.as_retriever(search_kwargs={"k": 3})


# 6. Local LLM

pipe = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=200,
    do_sample=False
)

llm = HuggingFacePipeline(pipeline=pipe)


# 7. Manual RAG (NO CHAINS)

def ask_question(query):
    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a highly reliable AI assistant.

RULES:
- Answer ONLY using the provided context.
- If answer is not present, say:
"I don't have enough information in the provided context."

CONTEXT:
{context}

QUESTION:
{query}

FINAL ANSWER:
"""

    result = llm.invoke(prompt)

    #  Clean output
    answer = result.replace(prompt, "").strip()

    sources = [f"Document {i+1}" for i in range(len(docs))]

    return answer, sources