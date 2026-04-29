class SafetyAgent:
    """第一道防线：安全合规审查"""
    def __init__(self):
        self.banned_words = ["暴力", "违禁品", "攻击性言论", "非法"]

    def audit(self, text: str) -> dict:
        for word in self.banned_words:
            if word in text:
                return {"is_safe": False, "reason": f"输入内容涉及敏感词: {word}"}
        return {"is_safe": True, "reason": "通过安全审计"}