class ReceptionistAgent:
    """第二道防线：意图识别与自动转人工判定"""
    def __init__(self):
        # 意图配置：描述，以及是否需要直接转人工
        self.intent_map = {
            "query": "进度查询",
            "tech": "技术支持",
            "complaint": "投诉反馈",
            "other": "通用咨询"
        }

    def analyze(self, text: str) -> dict:
        # 实际开发中此处调用 LLM 的 ChatCompletion 接口
        # 示例逻辑：根据关键词模拟推理
        confidence = 0.9
        
        if "查" in text or "到哪" in text:
            intent = "query"
        elif "坏了" in text or "怎么用" in text:
            intent = "tech"
        elif "投诉" in text or "生气" in text:
            intent = "complaint"
        else:
            intent = "other"
            confidence = 0.5  # 模拟置信度不足的情况

        # 核心逻辑：投诉或置信度低则触发转人工
        need_human = (intent == "complaint") or (confidence < 0.6)
        
        return {
            "intent": intent,
            "confidence": confidence,
            "need_human": need_human,
            "intent_name": self.intent_map.get(intent)
        }