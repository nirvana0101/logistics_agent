import google.generativeai as genai
import logging
# 确保你的 tools.py 里已经写好了符合 Docstring 规范的函数
from .tools import get_tracking_status, page_orders
from config import API_KEY, MODEL_NAME

logger = logging.getLogger(__name__)

class LogisticsAgent:
    def __init__(self, project_id: str, location: str):
        if not API_KEY:
            raise ValueError("未在 config.py 中找到 API_KEY")
        
        genai.configure(api_key=API_KEY)
        
        # 1. 先从核心工具开始调试，避免Token消耗过快
        # 只使用最核心的工具：查询物流状态和查询订单列表
        self.tools_list = [
        get_tracking_status,
        page_orders,
        create_order,           # 👈 确保这些核心功能在列表中
        create_shipping_order   # 👈 对应任务书中的“快速创建”需求
    ]
        
        # 2. 【核心修正】必须在这里传入 tools！
        # 如果这里没传，后面的 start_chat 就不支持自动调用
        self.model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            tools=self.tools_list  # 👈 这一行是关键
        )
        
        # 3. 现在这里就不会报错了
        self.chat = self.model.start_chat(enable_automatic_function_calling=True)
        logger.info("Native Agent 模式（全自动工具链）已激活。")

    def ask(self, user_input: str) -> str:
        """
        全自动处理入口：再也没有 regex，再也没有 elif 逻辑
        """
        try:
            # 3. 直接发送用户输入即可
            response = self.chat.send_message(user_input)
            
            # response.text 已经是模型根据工具返回结果组织好的“人话”了
            return response.text

        except Exception as e:
            logger.error(f"Agent 调用异常: {str(e)}")
            # 这里可以针对 429 错误做专门的处理
            if "429" in str(e):
                return "⚠️ 触发频率限制了，请稍等几十秒再试。"
            return "⚠️ 我现在无法连接到物流后端，请稍后再试。"

