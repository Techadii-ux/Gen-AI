from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path=r"11.Langchain_Document_Loaders\books",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

docs = loader.load()

# print(len(docs))

print(docs[1].page_content)
print(docs[1].metadata)