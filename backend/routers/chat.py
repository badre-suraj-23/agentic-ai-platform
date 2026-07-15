from fastapi import APIRouter, HTTPException

from schemas.chat import ChatRequest,ChatResponse
from services.llm import llm_service

router = APIRouter(
    prefix="/chat",
    tags=["chat"]
)

# @router.get("/")
# async def chat_home():
#     return {
#         "message": "welcome to Agentic Chat API"
#     }

@router.post(
    "/",response_model=ChatResponse,
    summary="Chat with Gemini AI"
    )
async def chat(request: ChatRequest):
    """
    Send user question to Gemini and return AI response.
    """

    try:
        answer = llm_service.generate_response(request.question)

        return ChatResponse(
            answer=answer
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error while generating : {str(e)}"
        )



  
