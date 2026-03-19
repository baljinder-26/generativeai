from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

template = PromptTemplate(
    input_variables=["topic"],
    template="""
You are a helpful assistant. Please explain the topic "{topic}" in a clear and simple manner.
Provide examples or analogies if needed, and ensure the explanation is easy to understand.
""") 
model = ChatOllama(model="llama3", temperature=0.9)
input_text=input("enter the user query")
output_parser = StrOutputParser()

chain = template | model | output_parser
response = chain.invoke({"topic": input_text})
print(response)


# Role of PromptTemplate in LangChain:

# 1. PromptTemplate helps create dynamic and reusable prompts by inserting variables (like topic).

# 2. It ensures consistent structure for inputs to the LLM.

# 3. This improves response quality and maintainability in applications.