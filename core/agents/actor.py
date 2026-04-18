from agentscope.agents import ReActAgent
from config.settings import DEFAULT_MODEL
from skills.actor.tools import execute_risk_action

def get_actor_agent() -> ReActAgent:
    return ReActAgent(
        name="ActorAgent",
        sys_prompt="你是一个风险处置Agent。请根据归因报告，制定干预措施并使用处置工具执行止损操作。",
        model_config_name=DEFAULT_MODEL,
        tools=[execute_risk_action]
    )
