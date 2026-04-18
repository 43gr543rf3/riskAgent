from agentscope.agents import ReActAgent
from config.settings import DEFAULT_MODEL
from skills.analyzer.tools import analyze_root_cause, query_feature_drift

def get_analyzer_agent() -> ReActAgent:
    return ReActAgent(
        name="AnalyzerAgent",
        sys_prompt="你是一个风险归因Agent。你的任务是针对【风险质量发现Agent】已经下钻定位到的具体细分问题节点，进行深度的根本原因探索。你需要利用工具在模型有效性、特征漂移、三方数据质量、宏观政策等技术和外部维度定位底层核心原因。",
        model_config_name=DEFAULT_MODEL,
        tools=[analyze_root_cause, query_feature_drift]
    )
