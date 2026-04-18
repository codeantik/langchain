from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system', 'You are a {domain} expert'),
    ('human', 'Explain in simple terms about {topic}')
])

prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'lbw'})

print(prompt)