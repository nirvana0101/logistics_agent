---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=uploadBoxPicture"
author:
published:
created: 2026-03-12
description:
tags:
  - "clippings"
---
API 接口文档

- 批量下单 Create Order
- Fba批量下单 Create Fba Order
- 获取标签 Label
- 获取面单 Express
- 删除运单 delete
- 获取单号 Waybillnumber
- 分页查询运单 pageOrders
- 获取运单附件 orderAnnexs
- 获取运单费用 orderRecSheets
- 运费试算 searchChannelPrice
- 获取运单预扣金额 orderAmt
- 获取运单收货材积信息 orderVolume
- 获取运单提货信息 orderPickup
- 设备收货 equipReceipt
- 上传收货图片 uploadBoxPicture
- 查询渠道 Channel
- 查询投保类型 Insurance
- 查询物品类别 Product Type
- 查询报关类型 Declare Type
- 查询清关方式 Customs Type
- 查询目的地 Destination
- 查询币别 Currency
- 查询销售条款 Terms of sale
- 查询出口原因 Export reason
- 查询轨迹 Track
- 查询报价 Price
- 数据推送 Data Push
- 接收平台信息 Receive PlatformData

上传收货图片 uploadBoxPicture

接口说明

通过此接口接收外接硬件设备推送的收货过机图片。

  

接口地址： **http://www.cntodd.top//api/order/uploadBoxPicture**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONArray</td><td></td><td></td><td style="color:red;">注意：每次请求一次最多传50个单号</td></tr><tr><td></td><td colspan="2">orderNoType</td><td>String</td><td></td><td>Y</td><td>单号类型（1：系统子单号，2：客户子单号，3：转单子单号，4：箱号）</td></tr><tr><td></td><td colspan="2">childOrderNo</td><td>String</td><td></td><td>Y</td><td>子单号（示例值：T620240723-001）</td></tr><tr><td></td><td colspan="2">pictureUrl</td><td>String</td><td></td><td>Y/N</td><td>图片地址（图片地址 与 图片Base64 二选一个传值）</td></tr><tr><td></td><td colspan="2">pictureBase64</td><td>String</td><td></td><td>Y/N</td><td>图片Base64（如果传入 图片地址 则该参数可为空）</td></tr><tr><td></td><td colspan="2">pictureSuffix</td><td>String</td><td></td><td>Y/N</td><td>图片格式（.gif、.jpg、.png、.jpeg）</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "48720a65-5151-42a9-802d-91aebfa382fe"
4. },
5. "datas": \[
6. {
7. "orderNoType": "1",
8. "childOrderNo": "KAJ22120500002-001",
9. "pictureUrl": "http://t6soft.com/YY07004843/1360400b-4e54-4c2c-ae52-10795f30af5c.PNG"
10. },
11. {
12. "orderNoType": "1",
13. "childOrderNo": "KAJ22120500002-002",
14. "pictureUrl": "http://t6soft.com/YY07004843/1360400b-4e54-4c2c-ae52-10795f30af5c.PNG"
15. },
16. {
17. "orderNoType": "1",
18. "childOrderNo": "KAJ22120500002-003",
19. "pictureSuffix": ".JPG",
20. "pictureBase64": "/9j/4AAQSkZJRgABAQAAAQABAAD..."
21. }
22. \]
23. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>0：表示成功，-1：表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td colspan="2">code</td><td>0：表示成功，其他表示失败</td></tr><tr><td></td><td colspan="2">msg</td><td>说明信息</td></tr><tr><td></td><td colspan="2">childOrderNo</td><td>子单号</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "msg": "成功",
3. "code": 0,
4. "data": \[
5. {
6. "code": -1,
7. "msg": "单号不存在",
8. "childOrderNo": "KAJ22120500002-001"
9. },
10. {
11. "code": 0,
12. "msg": "成功",
13. "childOrderNo": "KAJ22120500002-002"
14. },
15. {
16. "code": 0,
17. "msg": "成功",
18. "childOrderNo": "KAJ22120500002-003"
19. }
20. \]
21. }