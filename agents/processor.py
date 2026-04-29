from data.mock_db import ORDER_DB, KNOWLEDGE_BASE

class ProcessorAgent:
    """第三道防线：自动化业务执行"""
    def run(self, intent: str, text: str) -> str:
        if intent == "query":
            # 简单模拟单号提取逻辑
            for sn in ORDER_DB.keys():
                if sn in text.upper():
                    order = ORDER_DB[sn]
                    return f"查询到单号 {sn}：当前状态【{order['status']}】，位置：{order['location']}。"
            return "您的意图是查询，但未识别到有效单号。您可以输入如 SN001 进行查询。"
            
        elif intent == "tech":
            return f"技术支持回复：{KNOWLEDGE_BASE['保修时间']}。建议您先长按电源键重启尝试。"
            
        return "感谢您的咨询，相关信息已记录。"