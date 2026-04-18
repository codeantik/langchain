from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate(
    template='Give me a funny joke on {topic}',
    input_variables=['topic']
)

model = ChatOpenAI()

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(lambda x: len(x.split()))
})

chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = chain.invoke({ 'topic' : 'AI' })

print(result)

print("""{} \n word count: {}""".format(result['joke'], result['word_count']))

chain.get_graph().print_ascii()