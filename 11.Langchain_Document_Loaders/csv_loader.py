from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path=r'11.Langchain_Document_Loaders\Social_Network_Ads (1).csv')

data = loader.load()

print(data[0])