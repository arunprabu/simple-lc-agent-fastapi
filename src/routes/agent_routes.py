from fastapi import APIRouter
from src.services.agent_service import AgentService
from pydantic import BaseModel

router = APIRouter()

agent_service = AgentService()

class AgentRequest(BaseModel):
    query: str

@router.post("/agent")
def run_agent(req: AgentRequest):
    response = agent_service.execute_agent(req.query)
    
    return {"response": response}
