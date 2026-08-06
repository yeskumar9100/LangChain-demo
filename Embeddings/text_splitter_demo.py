from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load PDF
loader = PyPDFLoader("Documents/Yes_Kumar_SDE_Resume.pdf")
documents = loader.load()

print("Total Pages:", len(documents))

# Create Text Splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

# Split document into chunks
chunks = text_splitter.split_documents(documents)

print("\nTotal Chunks:", len(chunks))
print("-" * 50)

# Print first chunk
print(chunks[0].page_content)