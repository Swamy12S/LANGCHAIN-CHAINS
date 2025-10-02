from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


prompt1 = PromptTemplate(
    template = 'genarate a detailed report on {topic}',
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'generate a 5 points summary from the following text \n: {text}',
    input_variables = ['text']
)

model = ChatOpenAI()

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser    # this is the chain operator in langchain

result = chain.invoke({'topic':'artificial intelligence'})     # inside invoke we pass the input variables as dictionary
print(result)

chain.get_graph().print_ascii()     # this is the flowchart of the chain(like visualization)
