from agents.safety import SafetyAgent
from agents.receptionist import ReceptionistAgent
from agents.processor import ProcessorAgent

class AISyncSystem:
    def __init__(self):
        self.safety_agent = SafetyAgent()
        self.reception_agent = ReceptionistAgent()
        self.processor_agent = ProcessorAgent()

    def handle(self, user_input: str):
        print(f"\n>>> [用户]: {user_input}")

        # 1. 环节一：安全审查
        safety = self.safety_agent.audit(user_input)
        if not safety["is_safe"]:
            print(f"!!! [拦截]: {safety['reason']}")
            return

        # 2. 环节二：意图识别与分级
        analysis = self.reception_agent.analyze(user_input)
        print(f"--- [AI识别]: 意图={analysis['intent_name']}, 置信度={analysis['confidence']}")

        # 3. 环节三：长链推理后的转人工判定
        if analysis["need_human"]:
            print(f"@@@ [状态]: 触发“自动转人工”协议。原因: {analysis['intent_name']}需专人介入或识别模糊。")
            return

        # 4. 环节四：自动化闭环处理
        response = self.processor_agent.run(analysis["intent"], user_input)
        print(f"<<< [AI回复]: {response}")

if __name__ == "__main__":
    # 模拟运行演示
    bot = AISyncSystem()
    
    cases = [
        "SN001到哪了？帮我查下",     # 自动化路径
        "怎么修改密码？我坏了",       # 自动化路径
        "我真的非常生气，我要投诉！",  # 自动转人工路径
        "这种特殊的代码非法吗？",     # 安全拦截路径
        "呃，那个啥..."              # 低置信度转人工路径
    ]

    for case in cases:
        bot.handle(case)
        print("-" * 50)