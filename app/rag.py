from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-MiniLM-L3-v2"
)

# Load vector database
vectorstore = Chroma(
    persist_directory="vectorstore",
    embedding_function=embeddings
)

chat_history = []


def ask_question(question: str):

    global chat_history

    docs = vectorstore.similarity_search(question, k=4)

    if not docs:
        return "Sorry, I could not find relevant information in the uploaded document."

    # combine context
    context = "\n".join([doc.page_content for doc in docs])

    # create a cleaner response
    answer = summarize_context(question, context)

    chat_history.append((question, answer))

    return answer


def summarize_context(question, context):

    # simple summarization logic
    lines = context.split("\n")

    filtered_lines = []

    for line in lines:
        line = line.strip()
        if len(line) > 30:
            filtered_lines.append(line)

    # keep only first few relevant lines
    summary = "\n".join(filtered_lines[:6])

    return f"Answer based on the document:\n\n{summary}"