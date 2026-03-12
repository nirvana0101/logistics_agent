---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=orderRecSheets"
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

获取运单费用 orderRecSheets

接口说明

通过此接口可获取运单的应收费用。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/recsheet**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>JSONArray</td><td></td><td>Y</td><td>运单号,最多一次查询20个单号</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "clientid",
4. "token": "api-token"
5. },
6. "datas": {
7. "waybillnumber": \[
8. "HM08161647",
9. "SYS211112000010"
10. \]
11. }
12. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td></td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td></td><td>说明信息</td></tr><tr><td colspan="3">data</td><td>JSONArray</td><td></td></tr><tr><td></td><td colspan="2">searchNumber</td><td></td><td>查询的单号</td></tr><tr><td></td><td colspan="2">errormsg</td><td></td><td>错误信息，若存在错误则返回</td></tr><tr><td></td><td colspan="2">inrweight</td><td></td><td>收货实重</td></tr><tr><td></td><td colspan="2">inmweight</td><td></td><td>收货材重</td></tr><tr><td></td><td colspan="2">clientweight</td><td></td><td>计费重</td></tr><tr><td></td><td colspan="2">number</td><td></td><td>件数</td></tr><tr><td></td><td colspan="2">square</td><td></td><td>方数</td></tr><tr><td></td><td colspan="2">recsheetList</td><td>JSONArray</td><td>费用清单</td></tr><tr><td></td><td></td><td>sheetid</td><td></td><td>应收单据号</td></tr><tr><td></td><td></td><td>accountingperiod</td><td></td><td>会计期间</td></tr><tr><td></td><td></td><td>status</td><td></td><td>状态ID</td></tr><tr><td></td><td></td><td>statusName</td><td></td><td>状态名称</td></tr><tr><td></td><td></td><td>costtype</td><td></td><td>费用类型编码</td></tr><tr><td></td><td></td><td>costtypeName</td><td></td><td>费用类型名称</td></tr><tr><td></td><td></td><td>currencycode</td><td></td><td>币别编码</td></tr><tr><td></td><td></td><td>currencyname</td><td></td><td>币别名称</td></tr><tr><td></td><td></td><td>recamountrmb</td><td></td><td>应收金额(人民币)</td></tr><tr><td></td><td></td><td>recamount</td><td></td><td>应收金额</td></tr><tr><td></td><td></td><td>sourcetypeName</td><td></td><td>来源类型</td></tr><tr><td></td><td></td><td>price</td><td></td><td>单价</td></tr><tr><td></td><td></td><td>priceunitName</td><td></td><td>计价单位</td></tr><tr><td></td><td></td><td>priceunitnum</td><td></td><td>计价数量</td></tr><tr><td></td><td></td><td>recccyrate</td><td></td><td>应收汇率</td></tr><tr><td></td><td></td><td>recratedate</td><td></td><td>汇率时间</td></tr><tr><td></td><td></td><td>occurdate</td><td></td><td>发生日期</td></tr><tr><td></td><td></td><td>paydate</td><td></td><td>应对账日期</td></tr><tr><td></td><td></td><td>editdate</td><td></td><td>编辑日期</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "msg": "success",
3. "code": 0,
4. "data": \[
5. {
6. "searchNumber": "HM08161647",
7. "errormsg": "查询运单不存在"
8. },
9. {
10. "searchNumber": "SYS211112000010",
11. "waybillnumber": "SYS211112000010",
12. "pkid": 46604,
13. "number": 10,
14. "clientweight": 156.200,
15. "square": 2.160000,
16. "inmweight": 360.000,
17. "inrweight": 156.200,
18. "recsheetList": \[
19. {
20. "sheetid": "REC211202000001",
21. "orderpkid": 46604,
22. "accountingperiod": "202206",
23. "costtype": "CT0040",
24. "costtypename": "test",
25. "status": 1,
26. "statusName": "待审核",
27. "currencycode": "RMB",
28. "currencyname": "人民币",
29. "price": 10.0,
30. "priceunit": "ordernum",
31. "priceunitnum": 1.0,
32. "recamount": 10.0,
33. "recamountrmb": 10.0,
34. "priceunitName": "票数",
35. "recccyrate": 1.0,
36. "recratedate": "2021-12-02 16:26:55",
37. "sourcetype": 3,
38. "sourcetypeName": "手动添加",
39. "paydate": "2021-12-05 00:00:00",
40. "editdate": "2021-12-02 16:27:24",
41. "occurdate": "2021-12-02 16:26:55",
42. },
43. // ...
44. \]
45. }
46. \]
47. }