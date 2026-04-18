from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

text = """
Retrieval-Augmented Generation (RAG) is an AI approach that enhances large language models by combining them with external knowledge retrieval systems. Instead of relying solely on pre-trained data, a RAG system first retrieves relevant information from sources like databases, documents, or APIs, and then feeds this context into the model to generate more accurate and up-to-date responses. This process helps reduce hallucinations, improves factual correctness, and allows models to work effectively with domain-specific or real-time data without retraining. RAG is widely used in applications such as chatbots, document question-answering systems, and enterprise knowledge search, though its effectiveness depends heavily on the quality of the retrieval process and can introduce additional latency due to the extra retrieval step.

"""

loader = PyPDFLoader(
    file_path='dl-curriculum.pdf'
)

docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=10,
)

result = splitter.split_documents(docs)

print(result[0])