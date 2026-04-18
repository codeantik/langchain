from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model1 = ChatOpenAI()

model2 = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template="Create shot and crisp notes on the followinc topci \n {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Create quiz on the following topic \n {topic}",
    input_variables=['topic']
)

prompt3 = PromptTemplate(
    template='Merge the notes and quiz into a single document \n notes={notes} quiz={quiz}',
    input_variables=['notes', 'quiz']
)

parallel_chain = RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

result = chain.invoke({ 'topic': 'support vector machines' })

print(result)

chain.get_graph().print_ascii()