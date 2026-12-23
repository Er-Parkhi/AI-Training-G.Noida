from langchain.agents import create_agent
from langchain_openai import AzureChatOpenAI
from models.transport_model import (EmployeeRequest,TransportResponse)
from prompts.transport_prompt import (SYSTEM_PROMPT,HUMAN_PROMPT)
from agents.transport_agent import (
    calculate_bus_charges,
    calculate_cab_charges,
    campus_information)

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_VERSION)

Llm=AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_VERSION
)

tools=[calculate_bus_charges,calculate_cab_charges,campus_information]

#create the langchain agent

transport_agent=create_agent(
    model=Llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    response_format=TransportResponse
)

def process_employees_details(request:EmployeeRequest)->TransportResponse:
    user_prompt=HUMAN_PROMPT.format(
        emp_id=request.emp_id,
        emp_name=request.emp_name,
        place=request.place,
        transport_type=request.transport_type
    )

    result=transport_agent.invoke(
        {
            "messages":[
                {"role":"user",
                 "content":user_prompt}
            ]
        }
    )

    response=result["structured_response"]

    return response


