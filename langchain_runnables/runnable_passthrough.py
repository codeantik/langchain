from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

prompt1 = PromptTemplate(
    template='Give me a funny joke on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Explain the following joke \n {text}',
    input_variables=['text']
)

model = ChatOpenAI()

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser) 
})

chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = chain.invoke({ 'topic' : 'AI' })

print(result)

chain.get_graph().print_ascii()