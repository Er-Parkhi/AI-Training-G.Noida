from pydantic import SecretStr
from langchain_openai import AzureChatOpenAI 
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS 
from prompts.rag_prompt import SYSTEM_PROMPT, HUMAN_PROMPT

from config.settings import(
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)
from services.ingestion_service import get_embeddings, VECTOR_PATH

llm = AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=SecretStr(AZURE_OPENAI_API_KEY),
    api_version=AZURE_OPENAI_API_VERSION,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT
)

def ask_hr_policy(question:str):
    embeddings= get_embeddings()

    vector_store = FAISS.load_local(
        str(VECTOR_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    documents = retriever.invoke(question)

    if not documents:
        return {
            "question" : question,
            "answer" : "Information is not available in the HR policy.",
            "sources": []
        }

    # build context 
    context = "\n\n".join(
        doc.page_content for doc in documents
    )
    context = "\n\n".join(doc.page_content for doc in documents)
    print("=== RETRIEVED CONTEXT ===\n", context)
    





    user_prompt = HUMAN_PROMPT.format(
        context=context,
        question=question
    )


    response = llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", user_prompt)
    ])



    sources = list([
        doc.metadata.get("source", "Unknown")
        for doc in documents
    ])

    return{
        "question" :question,
        "answer" : response.content,
        "sources": sources

    }


    
