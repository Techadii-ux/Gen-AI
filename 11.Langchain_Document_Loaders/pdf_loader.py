from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r"11.Langchain_Document_Loaders\dl-curriculum.pdf")

docs = loader.load()

print(len(docs))

print(docs[0].page_content)

print(docs[1].metadata)
