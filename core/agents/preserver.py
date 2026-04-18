from agentscope.agents import DialogAgent
from config.settings import DEFAULT_MODEL

def get_preserver_agent() -> DialogAgent:
    return DialogAgent(
        name="PreserverAgent",
        sys_prompt="你是一个风险防范Agent。请总结处置经验，提炼为常态化的高效风控规则沉淀到知识库。",
        model_config_name=DEFAULT_MODEL
    )
