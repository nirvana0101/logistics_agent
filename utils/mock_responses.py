# 统一管理模拟的 API 返回数据


# 模拟物流轨迹查询响应
def get_mock_tracking_response(order_id: str):
    """
    模拟物流轨迹查询的响应数据
    """
    return {
        "order_id": order_id,
        "status": "运输中 (In Transit)",
        "last_update": "2026-03-12 08:00",
        "location": "Shenzhen Sorting Center",
        "tracking_history": [
            {
                "time": "2026-03-11 14:30",
                "location": "Shenzhen Warehouse",
                "status": "已揽收 (Collected)"
            },
            {
                "time": "2026-03-12 06:15",
                "location": "Shenzhen Sorting Center",
                "status": "已分拣 (Sorted)"
            },
            {
                "time": "2026-03-12 08:00",
                "location": "Shenzhen Sorting Center",
                "status": "运输中 (In Transit)"
            }
        ]
    }


# 模拟创建货运单响应
def get_mock_create_order_response(origin: str, destination: str):
    """
    模拟创建货运单的响应数据
    """
    import random
    shipment_id = f"SN-{random.randint(10000000, 99999999)}"
    return {
        "status": "success",
        "shipment_id": shipment_id,
        "summary": f"从 {origin} 发往 {destination} 的订单已生成",
        "estimated_delivery": "2026-03-20",
        "tracking_number": f"TRK-{random.randint(1000000000, 9999999999)}"
    }


# 模拟错误响应
def get_mock_error_response(error_type: str):
    """
    模拟错误响应数据
    """
    error_messages = {
        "invalid_order": "订单号无效，请检查后重新输入。",
        "missing_info": "缺少必要信息，请补充完整后重试。",
        "system_error": "系统暂时无法处理请求，请稍后重试。"
    }
    return {
        "status": "error",
        "message": error_messages.get(error_type, "未知错误")
    }
