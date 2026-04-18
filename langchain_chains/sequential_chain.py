from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI()

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Generate a 5 point summary from the following text \n {text}",
    input_variables=['text']
)


chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({ 'topic': 'Dark Web' })

print(result)

print(chain.get_graph().print_ascii())
