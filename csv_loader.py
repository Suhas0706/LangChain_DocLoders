from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path="Social_Network_Ads.csv", encoding="utf-8", autodetect_encoding=True)

documents = loader.load()

print(documents)