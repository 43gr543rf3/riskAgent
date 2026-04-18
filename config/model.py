import os
import json
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class ModelSettings(BaseSettings):
    # 定义需要的基础环境变量
    dashscope_api_key: str = ""
    
    # 支持从 .env 文件读取
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding='utf-8',
        extra='ignore' # 忽略多余的环境变量
    )

@lru_cache()
def get_settings():
    return ModelSettings()

def load_model_configs():
    settings = get_settings()
    
    # 载入统一配置文件
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
    
    # 从配置初始化 AgentScope，并通过 settings 动态获取 API Key
    configs = []
    for model_id, conf in config["models"].items():
        if "api_key_env" in conf:
            # 从 settings 对象中动态获取环境变量
            env_var_name = conf["api_key_env"].lower()
            conf["api_key"] = getattr(settings, env_var_name, None)
        configs.append(conf)
    
    return configs, config.get("default_model", "qwen-max")

MODEL_CONFIGS, DEFAULT_MODEL = load_model_configs()

