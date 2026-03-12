---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=equipReceipt"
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

设备收货 equipReceipt

接口说明

通过此接口接收外接硬件设备推送的订单操作信息。

  

接口地址： **http://www.cntodd.top//api/order/equipReceipt**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th>字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th><th>特殊说明</th></tr></thead><tbody><tr style="background-color: #FFB800;"><td>type</td><td>String</td><td></td><td>Y</td><td>扫描单号类型<br>Have：扫主单号（按票）<br>System：系统子单号<br>Fba：FBA箱号<br>Client：客户子单号<br>Transfer：转单子单号</td><td rowspan="5" style="color: red;font-weight: bold;">注意：此字段为API模式收货，无需登录T6系统</td></tr><tr style="background-color: #FFB800;"><td>userid</td><td>String</td><td></td><td>Y</td><td>仓库收货操作人（T6系统登录名）</td></tr><tr style="background-color: #FFB800;"><td>companycode</td><td>String</td><td></td><td>Y</td><td>收货公司</td></tr><tr style="background-color: #FFB800;"><td>sitecode</td><td>String</td><td></td><td>Y</td><td>收货站点</td></tr><tr style="background-color: #FFB800;"><td>token</td><td>String</td><td></td><td>Y</td><td>效验token</td></tr><tr><td>equipCode</td><td>String</td><td></td><td>Y</td><td colspan="2">设备编号 <span style="color:red;font-weight: bold;">注意：请与T6系统设备收货界面填写的设备编号保持一致，否则无法读取到数据</span></td></tr><tr><td>orderNo</td><td>String</td><td></td><td>Y</td><td colspan="2">扫描单号</td></tr><tr><td>weight</td><td>String</td><td></td><td>Y</td><td colspan="2">重量</td></tr><tr><td>weightunit</td><td>String</td><td></td><td>Y</td><td colspan="2">重量单位（kg / g）默认为 g</td></tr><tr><td>number</td><td>String</td><td></td><td>Y</td><td colspan="2">件数</td></tr><tr><td>length</td><td>String</td><td></td><td>Y</td><td colspan="2">长（cm）</td></tr><tr><td>width</td><td>String</td><td></td><td>Y</td><td colspan="2">宽（cm）</td></tr><tr><td>height</td><td>String</td><td></td><td>Y</td><td colspan="2">高（cm）</td></tr><tr><td>childimg</td><td>String</td><td></td><td>N</td><td colspan="2">过机拍照图片（Base64）</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "equipCode": "EC01",
3. "orderNo": "1Z64604F6796235492",
4. "weight": "100",
5. "weightunit": "g",
6. "number": "1",
7. "length": "50",
8. "width": "50",
9. "height": "50",
10. "childimg": "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQ=="
11. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr></tbody></table>

### 响应数据示例

### 响应数据

1. 成功：
2. {
3. "msg": "正常",
4. "code": "0"
5. }
6. 失败：
7. {
8. "msg": "推送数据失败，请在T6系统查看失败原因",
9. "code": "-1"
10. }