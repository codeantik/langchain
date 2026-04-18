from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

model = ChatOpenAI()

class Feedback(BaseModel):

    sentiment: Literal['positive', 'negative'] = Field(description='Give an appropriate feed')


feedback_parser = PydanticOutputParser(pydantic_object=Feedback)

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template="Classify the sentiment of the feedback into postive or negative \n {feedback} {format_instruction}",
    input_variables=['feedback'],
    partial_variables={'format_instruction': feedback_parser.get_format_instructions()}
)

classifier_chain = prompt1 | model | feedback_parser


feedback_prompt1 = PromptTemplate(
    template='Generate a response for the positive feedback \n {feedback}',
    input_variables=['feedback']
)

feedback_prompt2 = PromptTemplate(
    template='Generate a response for the negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', feedback_prompt1 | model | parser),
    (lambda x: x.sentiment == 'negative', feedback_prompt2 | model | parser),
    RunnableLambda(lambda x: "could not find an appropriate response for the ambiguous feedback")

)


chain = classifier_chain | branch_chain


result = chain.invoke({ 'feedback': 'This seems like a waste.' })

print(result)

chain.get_graph().print_ascii()

