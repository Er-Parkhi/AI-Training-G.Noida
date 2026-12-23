from config.settings import (AZURE_OPENAI_APIKEY,
AZURE_OPENAI_DEPLOYEMENTNAME,
AZURE_OPENAI_ENDPOINT)
from models.ai_model import (RequestFromAI,ResponseFromAI)
from prompts.ai_prompt import (HUMAN_PROMPT,SYSTEM_PROMPT)
from openai import OpenAI

#we are creating llm

Llm=OpenAI(
    api_key=AZURE_OPENAI_APIKEY,
    base_url=(f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/")
)

def generate_response_from_ai(request:RequestFromAI)->ResponseFromAI:
    user_prompt=HUMAN_PROMPT.format(
        ticket_id=request.ticket_id,
        employee_name=request.employee_name,
        department_name=request.department_name,
        issue_description=request.issue_description
    )
    response=Llm.responses.parse(
        model=AZURE_OPENAI_DEPLOYEMENTNAME,
        input=user_prompt,
        instructions=SYSTEM_PROMPT,
        text_format=ResponseFromAI
    )

    structured_response=response.output_parsed
    return structured_response