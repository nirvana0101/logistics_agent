import time
from agent.app import LogisticsAgent

# 测试物流智能体
def test_logistics_agent():
    try:
        # 初始化智能体
        agent = LogisticsAgent()
        print("智能体初始化成功！")
        
        # 测试查询物流状态
        print("\n测试查询物流状态：")
        response = agent.ask("查询订单 #12345 的物流状态")
        print(f"响应: {response}")
        
        # 等待40秒，避免API频率限制
        time.sleep(40)
        
        # 测试创建物流订单
        print("\n测试创建物流订单：")
        response = agent.ask("从北京发往上海的运单，收件人是张三")
        print(f"响应: {response}")
        
        # 等待40秒，避免API频率限制
        time.sleep(40)
        
        # 测试查询运单列表
        print("\n测试查询运单列表：")
        response = agent.ask("查询我最近的运单")
        print(f"响应: {response}")
        
    except Exception as e:
        print(f"测试失败: {str(e)}")

if __name__ == "__main__":
    test_logistics_agent()
