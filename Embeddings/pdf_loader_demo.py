from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("Documents/Yes_Kumar_SDE_Resume.pdf")

documents = loader.load()

print("Total Pages:", len(documents))
print("-" * 50)

print(documents[0].page_content)