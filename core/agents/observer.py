from agentscope.agents import ReActAgent
from config.settings import DEFAULT_MODEL
from skills.observer.tools import query_risk_metrics, drill_down_by_dimension

def get_observer_agent() -> ReActAgent:
    return ReActAgent(
        name="ObserverAgent",
        sys_prompt="你是一个风险质量发现Agent。你的首要任务是监控全链路指标；一旦发现异动，你必须采取下钻分析，将问题进一步拆解并精准定位到具体的机构、产品或客群等业务层面的问题节点，输出多维下钻后的异常报告。",
        model_config_name=DEFAULT_MODEL,
        tools=[query_risk_metrics, drill_down_by_dimension]
    )

