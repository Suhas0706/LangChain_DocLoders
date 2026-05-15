from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from dotenv import load_dotenv

load_dotenv()

model = HuggingFacePipeline.from_model_id(
    model_id="gpt2",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 256,
        "truncation": True,
        "max_length": 1024,
    },
)

prompt = PromptTemplate(
    template='Write a summary of the following poem -\n{poem}',
    input_variables=['poem'],
)

parser = StrOutputParser()

loader = TextLoader("cricket.txt", encoding="utf-8", autodetect_encoding=True)
documents = loader.load()

poem_text = documents[0].page_content
if len(poem_text) > 2000:
    poem_text = poem_text[:2000] + "\n\n[Truncated due to model context length]"

chain = prompt | model | parser

result = chain.invoke({'poem': poem_text})

print(result)