---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=orderAnnexs"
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

获取运单附件 orderAnnexs

接口说明

通过此接口可获取运单附件。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/orderAnnexs**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>String</td><td></td><td>Y</td><td>运单号</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. },
6. "datas": {
7. "waybillnumber": "1Z9T2T310307558953"
8. }
9. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td colspan="2">type</td><td>附件类型 other:其他附件，pod:POD附件</td></tr><tr><td></td><td colspan="2">name</td><td>附件名</td></tr><tr><td></td><td colspan="2">annex</td><td>附件URL地址</td></tr><tr><td></td><td colspan="2">editor</td><td>上传人</td></tr><tr><td></td><td colspan="2">editdate</td><td>上传时间</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功",
4. "data": \[
5. {
6. "type": "other",
7. "name": "1ZSTNGDDEI1602233905332.jpg",
8. "annex": "http://192.168.1.88:9999/resources/upload/order/annex/2022-5/SNQODJVBDI1651912185366.jpg",
9. "editor": "大伟",
10. "editdate": "2022-05-07 16:29:45"
11. }
12. \]
13. }