def query_risk_metrics(metric_name: str, date: str) -> dict:
    """
    查询指定的风控全链路指标（获客、准入、放款、贷后、回收）是否存在异动。
    
    Args:
        metric_name (str): 指标名称，如 '准入拒绝率', '首逾期率'
        date (str): 查询日期, YYYY-MM-DD
    """
    return {
        "status": "success",
        "date": date,
        "metric": metric_name,
        "current_value": "5.2%",
        "threshold": "10%",
        "is_abnormal": True,
        "msg": f"检测到 {metric_name} 异动偏离"
    }

def drill_down_by_dimension(metric_name: str, dimension: str) -> dict:
    """
    对异动指标进行下钻分析，拆解到具体维度定位问题来源。
    
    Args:
        metric_name (str): 发生异动的指标名称
        dimension (str): 下钻维度，目前支持 '机构' (institution), '产品' (product), '客群' (customer_segment)
    """
    return {
        "status": "success",
        "metric": metric_name,
        "dimension": dimension,
        "drill_down_result": f"在 {dimension} 维度下，发现子类对象 A (如某特定渠道/分行) 异常贡献度达到 80%",
        "msg": f"已成功定位到具体的 {dimension} 层面问题节点"
    }
