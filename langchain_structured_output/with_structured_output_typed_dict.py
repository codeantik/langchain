from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv()

model = ChatOpenAI()


# schema

class Review(TypedDict):

    key_themes: Annotated[list[str], 'Write down all the key themes discussed in the review and return in a list']
    summary: Annotated[str, 'A brief summary of the review']
    sentiment: Annotated[Literal['pos', 'neg'], 'Return sentiment of the tone of review']
    pros: Annotated[Optional[list[str]], "Write down all the pros inside a list"]
    const: Annotated[Optional[list[str]], "Write down all the const inside a list"]



structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""This product strikes an impressive balance between performance, design, and usability, making it a compelling option in its category. The build quality feels premium, with thoughtful attention to detail that enhances both durability and user experience. Performance-wise, it handles demanding tasks efficiently, with minimal lag and consistent reliability even under extended use.

One of its standout aspects is the intuitive interface, which lowers the learning curve without sacrificing depth for advanced users. The feature set is robust, covering most real-world use cases, though a few niche capabilities are either limited or require workarounds. Additionally, while the overall experience is smooth, there are occasional minor inconsistencies that could be refined in future updates.

From a value perspective, it justifies its price well, especially for users seeking a dependable, all-around solution rather than specialized functionality. Overall, it’s a thoughtfully engineered product that delivers where it matters most, with only a few areas that leave room for improvement.
""")

print(result)
print(result['summary'])
print(result['sentiment'])