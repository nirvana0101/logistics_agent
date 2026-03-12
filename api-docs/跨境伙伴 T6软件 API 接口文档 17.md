---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=productType"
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

查询物品类别 Product Type

接口说明

通过此接口可查询系统支持的物品类别信息。

  

接口地址： **http://www.cntodd.top//api/getProductType**

请求方式： **GET**

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td colspan="2">code</td><td>物品类别编码</td></tr><tr><td></td><td colspan="2">cnname</td><td>中文名</td></tr><tr><td></td><td colspan="2">enname</td><td>英文名</td></tr><tr><td></td><td colspan="2">productname</td><td>品名</td></tr><tr><td></td><td colspan="2">batteryflag</td><td>是否带电： 1 带电，0 不带电</td></tr><tr><td></td><td colspan="2">isinputbattery</td><td>是否录入电池信息： 1 是，0 否</td></tr><tr><td></td><td colspan="2">batterydesc</td><td>电池描述信息</td></tr></tbody></table>

### 响应数据示例

### 响应数据

1. {
2. "msg": "success",
3. "code": 0,
4. "data": \[
5. {
6. "code": 1,
7. "cnname": "普货",
8. "batteryflag": 0,
9. "productname": "普货",
10. "isinputbattery": 0,
11. "batterydesc": "",
12. "enname": "General goods"
13. },
14. {
15. "code": 2,
16. "cnname": "内置电池产品",
17. "batteryflag": 1,
18. "productname": "手机,电子表,笔记本",
19. "isinputbattery": 1,
20. "batterydesc": "有内置电池",
21. "enname": "electrify"
22. }
23. \]
24. }