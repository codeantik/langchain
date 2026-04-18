from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate(
    template='Give me a funny joke on {topic}',
    input_variables=['topic']
)

prompt1 = PromptTemplate(
    template='Explain the following joke \n {text}',
    input_variables=['text']
)

model = ChatOpenAI()

parser = StrOutputParser()

chain = RunnableSequence(prompt, model, parser, prompt1, model, parser)

result = chain.invoke({ 'topic' : 'AI' })

print(result)

chain.get_graph().print_ascii()