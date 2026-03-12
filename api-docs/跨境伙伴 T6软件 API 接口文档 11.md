---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=orderVolume"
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

获取运单收货材积信息 orderVolume

接口说明

通过此接口可获取运单的收货材积相关信息。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/orderVolume**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>JSONArray</td><td></td><td>Y</td><td>运单号,最多一次查询20个单号，与系统单号二选一提交即可</td></tr><tr><td></td><td colspan="2">systemnumber</td><td>JSONArray</td><td></td><td>Y</td><td>系统单号,最多一次查询20个单号，与运单号二选一提交即可</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "test",
4. "token": "7a6a2c0d-7508-4113-9c64-037f67e7a13c"
5. },
6. "datas": {
7. "waybillnumber": \[
8. "9316760611",
9. "EV00000001847CN",
10. "SYS211112000010"
11. \]
12. }
13. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="4">字段名称</th><th>字段类型</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td></td><td></td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="3">msg</td><td></td><td></td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td><td>JSONArray</td><td></td></tr><tr><td colspan="2"></td><td>searchNumber</td><td></td><td></td><td>查询的单号</td></tr><tr><td colspan="2"></td><td>errormsg</td><td></td><td></td><td>错误信息，若存在错误则返回</td></tr><tr><td colspan="2"></td><td>systemnumber</td><td></td><td></td><td>系统单号</td></tr><tr><td colspan="2"></td><td>waybillnumber</td><td></td><td></td><td>运单号</td></tr><tr><td colspan="2"></td><td>customernumber1</td><td></td><td></td><td>客户参考号1</td></tr><tr><td colspan="2"></td><td>forecastweight</td><td></td><td></td><td>预报重</td></tr><tr><td colspan="2"></td><td>forecastmweight</td><td></td><td></td><td>预报材重</td></tr><tr><td colspan="2"></td><td>inrweight</td><td></td><td></td><td>收货实重</td></tr><tr><td colspan="2"></td><td>inmweight</td><td></td><td></td><td>收货材重</td></tr><tr><td colspan="2"></td><td>inweight</td><td></td><td></td><td>收货结算重</td></tr><tr><td colspan="2"></td><td>square</td><td></td><td></td><td>方数</td></tr><tr><td colspan="2"></td><td>number</td><td></td><td></td><td>总件数</td></tr><tr><td colspan="2"></td><td>volumes</td><td></td><td>JSONArray</td><td>收货材积</td></tr><tr><td colspan="3"></td><td>number</td><td></td><td>箱序号</td></tr><tr><td colspan="3"></td><td>prenum</td><td></td><td>件数</td></tr><tr><td colspan="3"></td><td>prelength</td><td></td><td>长</td></tr><tr><td colspan="3"></td><td>prewidth</td><td></td><td>宽</td></tr><tr><td colspan="3"></td><td>preheight</td><td></td><td>高</td></tr><tr><td colspan="3"></td><td>prerweight</td><td></td><td>单件实重</td></tr><tr><td colspan="3"></td><td>preweight</td><td></td><td>单件结算重</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "msg": "success",
3. "code": 0,
4. "data": \[
5. {
6. "searchNumber": "9316760611",
7. "success": true,
8. "systemnumber": "8960230517000059",
9. "waybillnumber": "9316760611",
10. "customernumber1": "8960230517000059",
11. "forecastweight": 1.000,
12. "forecastmweight": 0.166,
13. "inweight": 0.000,
14. "inmweight": 0.000,
15. "inrweight": 0.000,
16. "square": 0.001000,
17. "number": 1,
18. "volumes": \[\]
19. },
20. {
21. "searchNumber": "EV00000001847CN",
22. "success": true,
23. "systemnumber": "TEST230506000014",
24. "waybillnumber": "EV00000001847CN",
25. "customernumber1": "TEST230506000014",
26. "forecastweight": 0.000,
27. "forecastmweight": 5.000,
28. "inweight": 30.000,
29. "inmweight": 5.000,
30. "inrweight": 0.000,
31. "square": 0.030000,
32. "number": 3,
33. "volumes": \[
34. {
35. "number": "1-2",
36. "prewidth": 20.000,
37. "prelength": 10.000,
38. "preweight": 10.000,
39. "prenum": 2,
40. "preheight": 50.000,
41. "prerweight": 0.000
42. },
43. {
44. "number": "3",
45. "prewidth": 20.000,
46. "prelength": 10.000,
47. "preweight": 10.000,
48. "prenum": 1,
49. "preheight": 50.000,
50. "prerweight": 0.000
51. }
52. \]
53. },
54. {
55. "searchNumber": "SYS211112000010",
56. "success": false,
57. "msg": "运单不存在"
58. }
59. \]
60. }