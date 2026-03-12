---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=track"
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

查询轨迹 Track

接口说明

通过此接口可查询系统运单的轨迹信息。

  

接口地址： **http://www.cntodd.top//api/track**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="2"></td><td>inc</td><td>String</td><td>50</td><td></td><td>轨迹事件类型编码</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>JSONArray</td><td></td><td>Y</td><td>系统单号，与运单号，客户参考号三选一提交即可<br>示例值: [ "1Z64104F6795715591", "1Z5VT6220478322140" ]</td></tr><tr><td></td><td colspan="2">systemnumber</td><td>JSONArray</td><td></td><td>Y</td><td>系统单号，与运单号，客户参考号三选一提交即可<br>示例值: [ "1Z64104F6795715591", "1Z5VT6220478322140" ]</td></tr><tr><td></td><td colspan="2">customernumber</td><td>JSONArray</td><td></td><td>Y</td><td>系统单号，与运单号，客户参考号三选一提交即可<br>示例值: [ "T6241214001", "T6241214002" ]</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. },
6. "datas": {
7. "waybillnumber": \[
8. "EV00000001790CN",
9. "5722916732",
10. \]
11. }
12. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">code</td><td>接口请求是否通过 0：表示接口请求通过，其他：表示失败</td></tr><tr><td colspan="3">msg</td><td>说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td colspan="2">searchNumber</td><td>查件单号</td></tr><tr><td></td><td colspan="2">errormsg</td><td>单号错误信息</td></tr><tr><td></td><td colspan="2">systemnumber</td><td>系统单号</td></tr><tr><td></td><td colspan="2">waybillnumber</td><td>运单号</td></tr><tr><td></td><td colspan="2">tracknumber</td><td>转单号</td></tr><tr><td></td><td colspan="2">countrycode</td><td>目的地国家编码</td></tr><tr><td></td><td colspan="2">orderstatus</td><td>运单状态编码</td></tr><tr><td></td><td colspan="2">orderstatusName</td><td>运单状态名称</td></tr><tr><td></td><td colspan="2">trackItems</td><td>主单号轨迹 - JSONArray</td></tr><tr><td></td><td></td><td>trackdate</td><td>轨迹时间</td></tr><tr><td></td><td></td><td>trackdate_utc8</td><td>轨迹时间（东八区时间 UTC8）</td></tr><tr><td></td><td></td><td>location</td><td>所在地</td></tr><tr><td></td><td></td><td>info</td><td>轨迹说明</td></tr><tr><td></td><td></td><td>responsecode</td><td>响应状态码</td></tr><tr><td></td><td colspan="2">subOrderList</td><td>子单号数组，仅展示有子单轨迹的子单号</td></tr><tr><td></td><td colspan="2">subOrderTrackItems</td><td>子单号轨迹 JSONObject对象，key为对应的子单号</td></tr><tr><td></td><td></td><td>trackdate</td><td>子单号轨迹时间</td></tr><tr><td></td><td></td><td>trackdate_utc8</td><td>子单号轨迹时间（东八区时间 UTC8）</td></tr><tr><td></td><td></td><td>location</td><td>子单号所在地</td></tr><tr><td></td><td></td><td>info</td><td>子单号轨迹说明</td></tr><tr><td></td><td></td><td>responsecode</td><td>子单号响应状态码</td></tr></tbody></table>

### 响应数据示例

### 响应数据

1. {
2. "msg": "success",
3. "code": 0,
4. "data": \[
5. {
6. "searchNumber": "EV00000001790CN",
7. "systemnumber": "SYS211214000024",
8. "waybillnumber": "EV00000001790CN",
9. "tracknumber": "1ZXA67480392556190",
10. "countrycode": "CN",
11. "orderstatus": "Sign",
12. "orderstatusName": "已签收",
13. "trackItems": \[
14. {
15. "location": "OXNARD, CA, US",
16. "trackdate\_utc8": "2021-11-16 15:40:00",
17. "trackdate": "2021-11-16 15:40:00",
18. "info": "已递送 ",
19. "responsecode": "OT001"
20. },
21. {
22. "location": "Ventura, CA, United States",
23. "trackdate\_utc8": "2021-11-16 02:34:00",
24. "trackdate": "2021-11-16 02:34:00",
25. "info": "抵达设施",
26. "responsecode": "OT001"
27. },
28. {
29. "location": "Ontario, CA, United States",
30. "trackdate\_utc8": "2021-11-15 23:24:00",
31. "trackdate": "2021-11-15 23:24:00",
32. "info": "离开设施",
33. "responsecode": "OT001"
34. },
35. {
36. "location": "Ontario, CA, United States",
37. "trackdate\_utc8": "2021-11-15 14:55:00",
38. "trackdate": "2021-11-15 14:55:00",
39. "info": "起运地扫描",
40. "responsecode": "OT001"
41. },
42. {
43. "location": "United States",
44. "trackdate\_utc8": "2021-10-23 06:54:00",
45. "trackdate": "2021-10-23 06:54:00",
46. "info": "发件人已创建标签，但是 UPS 尚未收到包裹。 ",
47. "responsecode": "OT001"
48. }
49. \],
50. "subOrderList": \[
51. "1ZXA67480392003410",
52. "1ZXA67480390054468",
53. // 存在轨迹的子单号
54. \],
55. "subOrderTrackItems": {
56. "1ZXA67480392003410": \[
57. {
58. "location": "OXNARD, CA, US",
59. "trackdate\_utc8": "2021-11-16 15:40:00",
60. "trackdate": "2021-11-16 15:40:00",
61. "info": "已递送 ",
62. "responsecode": "OT001"
63. }
64. \],
65. "1ZXA67480390054468": \[
66. {
67. "location": "OXNARD, CA, US",
68. "trackdate\_utc8": "2021-11-16 15:40:00",
69. "trackdate": "2021-11-16 15:40:00",
70. "info": "已递送 ",
71. "responsecode": "OT001"
72. },

74. {
75. "location": "United States",
76. "trackdate\_utc8": "2021-10-23 06:54:00",
77. "trackdate": "2021-10-23 06:54:00",
78. "info": "发件人已创建标签，但是 UPS 尚未收到包裹。 ",
79. "responsecode": "OT001"
80. }
81. \],
82. // 存在轨迹的子单及其轨迹信息
83. }
84. },
85. {
86. "waybillnumber": "5722916732",
87. "searchNumber": "5722916732",
88. "errormsg": "无效的单号"
89. }
90. \]
91. }