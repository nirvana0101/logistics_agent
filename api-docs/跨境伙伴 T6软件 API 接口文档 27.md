---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=receivePlatformData"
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

接收平台信息 Receive PlatformData

接口说明

通过此接口可接收平台标签和尾程单号

  

接口地址： **http://www.cntodd.top//api/receivePlatformData**

请求方式： **POST**

公共请求格式

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2"></td><td>code</td><td>String</td><td></td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td></td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3"></td><td>numbertype</td><td>String</td><td>Y</td><td>单号类型，0=系统单号，1=参考号，2=运单号</td></tr><tr><td colspan="3">datas</td><td>JSONArray</td><td></td><td></td><td>推送的数据内容</td></tr><tr><td colspan="3"></td><td>systemnumber</td><td>String</td><td>Y</td><td>单号</td></tr><tr><td colspan="3"></td><td>platformbillid</td><td>String</td><td></td><td>尾程单号；尾程单号或者标签URL选其一</td></tr><tr><td colspan="3"></td><td>labeldata</td><td>String</td><td></td><td>标签文件URL路径；尾程单号或者标签URL选其一</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code":"KJHB",
4. "token":"c60bf762-01f7-470e-8c8f-acde06c81fed",
5. },
6. "numbertype":"0",//单号类型，0=系统单号，1=参考号，2=运单号
7. "datas": \[{
8. "systemnumber":"test001",//单号
9. "platformbillid":"PO-123456",//尾程单号
10. "labeldata":"http://dev.t6soft.com/resources/upload/order/label/platformLabel/2025-06-09/PO-164-15445377874552035/PO-164-15445377874552035.PDF"  //PDF文件URL路径
11. }\]
12. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>String</td><td>Y</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">msg</td><td>String</td><td></td><td>说明信息</td></tr><tr><td colspan="2">datas</td><td>JSONArray</td><td></td><td>异常数组</td></tr><tr><td colspan=""></td><td>systemnumber</td><td>String</td><td>Y</td><td>单号</td></tr><tr><td colspan=""></td><td>code</td><td>String</td><td>Y</td><td>0：成功，其他表示异常</td></tr><tr><td colspan=""></td><td>msg</td><td>String</td><td>Y</td><td>具体异常信息</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "接收成功",
4. "datas": \[{
5. "systemnumber": "单号",
6. "code": "-1",
7. "msg": "文件异常"
8. }\]
9. }