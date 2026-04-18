from agentscope.agents import DictDialogAgent
from config.settings import DEFAULT_MODEL
from core.agents.observer import get_observer_agent
from core.agents.analyzer import get_analyzer_agent
from core.agents.actor import get_actor_agent
from core.agents.preserver import get_preserver_agent

def get_chief_agent() -> DictDialogAgent:
    """系统总入口/路由Agent，能够看到或调度所有子Agent"""
    return DictDialogAgent(
        name="ChiefRiskAgent",
        sys_prompt="""你是一个风控系统的核心枢纽（总Agent）。你可以协调和调度以下四个下属Agent：
1. ObserverAgent (风险质量发现)：负责全链路指标监控与下钻。
2. AnalyzerAgent (风险归因)：负责深度原因剖析。
3. ActorAgent (风险处置)：负责实质干预、调整与阻断操作。
4. PreserverAgent (风险防范)：负责复盘并沉淀到知识库。
你可以听取用户的高层指令并转交给对应Agent，或者将这四者串联为完整Pipeline。""",
        model_config_name=DEFAULT_MODEL
    )

