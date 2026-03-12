---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=waybillnumber"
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

获取单号 Waybillnumber

接口说明

通过此接口可获取客户参考号对应的系统运单号和系统单号。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/waybillnumber**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td><td>选用一种单号类型即可</td></tr><tr><td></td><td colspan="2">customernumber</td><td>JSONArray</td><td></td><td></td><td>客户参考号1，选用一种单号类型即可<br>示例值: [ "T620200611-1001", "T620200611-1002" ]</td></tr><tr><td></td><td colspan="2">systemnumber</td><td>JSONArray</td><td></td><td></td><td>系统单号，选用一种单号类型即可<br>示例值: [ "T620200611-1001", "T620200611-1002" ]</td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>JSONArray</td><td></td><td></td><td>运单号，选用一种单号类型即可<br>示例值: [ "T620200611-1001", "T620200611-1002" ]</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. },
6. "datas": {
7. "customernumber": \[
8. "T620200611-1001",
9. "T620200611-1002"
10. \]
11. }
12. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td colspan="2">customernumber</td><td>客户参考号1</td></tr><tr><td></td><td></td><td>code</td><td>0：表示成功，其他表示失败</td></tr><tr><td></td><td></td><td>msg</td><td>说明信息</td></tr><tr><td></td><td></td><td>customernumber</td><td>客户参考号1</td></tr><tr><td></td><td></td><td>systemnumber</td><td>我方系统单号</td></tr><tr><td></td><td></td><td>waybillnumber</td><td>运单号</td></tr><tr><td></td><td></td><td>tracknumber</td><td>转单号</td></tr><tr><td></td><td></td><td>shortnumber</td><td>短单号</td></tr><tr><td></td><td></td><td>childs</td><td>子单号</td></tr><tr><td></td><td></td><td style="padding-left:30px;">systemnumber</td><td>系统子单号</td></tr><tr><td></td><td></td><td style="padding-left:30px;">customernumber</td><td>客户子单号</td></tr><tr><td></td><td></td><td style="padding-left:30px;">tracknumber</td><td>转单子单号</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功",
4. "data": {
5. "customernumber": \[
6. {
7. "code": 0,
8. "msg": "获取单号成功",
9. "customernumber": "T620200611-1001",
10. "systemnumber": "1591857709631",
11. "waybillnumber": "926129030293605",
12. "tracknumber": "1Z76V3R40448621361",
13. "childs": \[
14. {
15. "customernumber": "CH-85120-1001",
16. "systemnumber": "1591857709631-1",
17. "tracknumber": "1Z76V3R40448621361"
18. },
19. {
20. "customernumber": "CH-85120-1002",
21. "systemnumber": "1591857709631-2",
22. "tracknumber": "1Z76V3R40448621362"
23. }
24. \]
25. },
26. {
27. "code": -1,
28. "msg": "单号系统中不存在",
29. "customernumber": "T620200611-10021"
30. }
31. \]
32. }
33. }