from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader(
    file_path='dl-curriculum.pdf'
)

docs = loader.load()

print(docs[0])