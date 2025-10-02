from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template = 'what is the 5 intresting fact about {topic}',
    input_variables = ['topic']
)

model = ChatOpenAI()                                                      

parser = StrOutputParser()                                              

chain = prompt | model | parser    # this is the chain operator in langchain 

result = chain.invoke ({'topic':'virat kohili'})     # inside invoke we pass the input variables as dictionary

print(result)

chain.get_graph().print_ascii()     # this is the flowchart of the chain(like visualization)
