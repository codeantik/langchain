from langchain_community.document_loaders import TextLoader

loader = TextLoader(
    file_path='cricket.txt',
    encoding='utf-8'
)

docs = loader.load()

doc = docs[0]

print(doc.metadata)

print(doc.page_content)