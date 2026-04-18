import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from agentscope.message import Msg
import agentscope
from config.settings import MODEL_CONFIGS
from core.agents import get_observer_agent, get_analyzer_agent, get_actor_agent, get_preserver_agent, get_chief_agent

# 必须保证由于重构在此处初始化配置
agentscope.init(model_configs=MODEL_CONFIGS)

router = APIRouter()

# 实例化 Agents
chief = get_chief_agent()
observer = get_observer_agent()
analyzer = get_analyzer_agent()
actor = get_actor_agent()
preserver = get_preserver_agent()

async def generate_sse_response(agent, instruction: str):
    """
    将Agent的执行过程封转为SSE流
    """
    try:
        # User message
        user_msg = Msg(name="User", role="user", content=instruction)
        
        # Generator for streaming (AgentScope doesn't natively yield stream to FastAPI without custom callbacks, 
        # this is a simplified structure simulating streaming the final response or intermediate thoughts).
        yield f"data: {json.dumps({'status': 'processing', 'agent': agent.name})}\n\n"
        
        # 实际调用 agent
        response = agent(user_msg)
        
        yield f"data: {json.dumps({'status': 'completed', 'content': response.content})}\n\n"
    except Exception as e:
        yield f"data: {json.dumps({'status': 'error', 'message': str(e)})}\n\n"


@router.post("/agent/chief/run")
async def run_chief(instruction: str):
    """调起总风险Agent进行中枢调度"""
    return StreamingResponse(generate_sse_response(chief, instruction), media_type="text/event-stream")

@router.post("/agent/observer/run")
async def run_observer(instruction: str):
    """独立调起风险发现Agent"""
    return StreamingResponse(generate_sse_response(observer, instruction), media_type="text/event-stream")

@router.post("/agent/analyzer/run")
async def run_analyzer(instruction: str):
    """独立调起风险归因Agent"""
    return StreamingResponse(generate_sse_response(analyzer, instruction), media_type="text/event-stream")

@router.post("/agent/actor/run")
async def run_actor(instruction: str):
    """独立调起风险处置Agent"""
    return StreamingResponse(generate_sse_response(actor, instruction), media_type="text/event-stream")

@router.post("/agent/preserver/run")
async def run_preserver(instruction: str):
    """独立调起风险防范Agent"""
    return StreamingResponse(generate_sse_response(preserver, instruction), media_type="text/event-stream")
