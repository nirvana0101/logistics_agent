#!/usr/bin/env python3
"""
物流API智能体演示脚本
"""

import os
from agent.app import LogisticsAgent
from config import PROJECT_ID, LOCATION


def main():
    """主函数，演示智能体的功能"""
    # 使用配置文件中的项目信息
    project_id = PROJECT_ID
    location = LOCATION

    print("初始化物流智能体...")
    try:
        # 初始化智能体
        agent = LogisticsAgent(project_id=project_id, location=location)

        print("物流智能体初始化成功！")
        print("你可以询问以下问题：")
        print("1. 查询订单状态：例如 '帮我查下 #12345 的运输状态'")
        print("2. 创建货运单：例如 '创建从深圳到洛杉矶的新货运单'")
        print("输入 'exit' 退出程序\n")

        # 交互循环
        while True:
            user_input = input("请输入您的问题: ")

            if user_input.lower() == 'exit':
                print("感谢使用物流智能体，再见！")
                break

            print("正在处理您的请求...")
            try:
                response = agent.ask(user_input)
                print(f"智能体回复: {response}\n")
            except Exception as e:
                print(f"处理请求时出错: {str(e)}\n")
                print("提示：请确保您已正确设置 Google Cloud 项目信息和认证凭据。")
                print("如果没有 Google Cloud 环境，您可以修改代码使用本地模拟模式。\n")
                break

    except Exception as e:
        print(f"初始化智能体时出错: {str(e)}")
        print("提示：请确保您已正确设置 Google Cloud 项目信息和认证凭据。")
        print("如果没有 Google Cloud 环境，您可以修改代码使用本地模拟模式。")


if __name__ == "__main__":
    main()
