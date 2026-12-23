from urllib import response

from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.ai_student_model import (StudentAnalysis,StudentRequest,StudentResponse)
from config.settings import (AZURE_OPENAI_API_KEY,AZURE_OPENAI_API_VERSION, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_ENDPOINT)
from prompts.ai_student_prompt import (SYSTEM_PROMPT,HUMAN_PROMPT)

#create LLM
llm=AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
    api_version=AZURE_OPENAI_API_VERSION,
    api_key=AZURE_OPENAI_API_KEY
    )

#structured LLM
llm_structured=llm.with_structured_output(StudentAnalysis)
prompt=ChatPromptTemplate.from_messages(
    [
        ("system",SYSTEM_PROMPT),
        ("human",HUMAN_PROMPT)
    ]
)

#create the Langchain

chain=prompt | llm_structured
#the chain invoking is in dictionary form
def analyze_response_student(request:StudentRequest)->StudentResponse:
    result=chain.invoke({
        "student_name":request.student_name,
        "python_marks":request.python_marks,
        "sql_marks":request.sql_marks,
        "genai_marks":request.genai_marks
    })
    response=StudentResponse(
        student_name=request.student_name,
        python_marks=request.python_marks,
        sql_marks=request.sql_marks,
        genai_marks=request.genai_marks,
    **result.model_dump())
    return response

