---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=channel"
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

查询渠道 Channel

接口说明

通过此接口可查询系统渠道信息。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/channel**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. }
6. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>接口请求是否通过0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">msg</td><td>说明信息</td></tr><tr><td colspan="2">data</td><td></td></tr><tr><td></td><td>channelid</td><td>渠道代码</td></tr><tr><td></td><td>channeltype</td><td>渠道类型</td></tr><tr><td></td><td>channelname</td><td>渠道简称</td></tr><tr><td></td><td>channelnamecn</td><td>渠道中文名称</td></tr><tr><td></td><td>channelnameen</td><td>渠道英文名称</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功",
4. "data": \[
5. {
6. "channelid": "CN\_EMS",
7. "channeltype": "快递",
8. "channelname": "中国邮政",
9. "channelnamecn": "中国邮政",
10. "channelnameen": "China Post"
11. },
12. {
13. "channelid": "HK\_TNT",
14. "channeltype": "专线",
15. "channelname": "香港TNT",
16. "channelnamecn": "香港TNT",
17. "channelnameen": "Hong Kong TNT"
18. },
19. {
20. "channelid": "MS\_KQ",
21. "channeltype": "专线",
22. "channelname": "美森快船",
23. "channelnamecn": "美森快船",
24. "channelnameen": "Mason Clippers"
25. }
26. \]
27. }