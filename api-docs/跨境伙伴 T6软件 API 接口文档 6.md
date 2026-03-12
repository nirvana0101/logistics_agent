---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=pageOrders"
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

分页查询运单 pageOrders

接口说明

通过此接口可获取运单信息

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址： **http://www.cntodd.top//api/order/pageOrders**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">page</td><td>JSONObject</td><td></td><td></td></tr><tr><td></td><td colspan="2">page</td><td>Integer</td><td>Y</td><td>第几页</td></tr><tr><td></td><td colspan="2">limit</td><td>Integer</td><td>Y</td><td>每页多少条</td></tr><tr><td colspan="3">datas</td><td>JSONObject</td><td></td><td></td></tr><tr><td></td><td colspan="2">datatype</td><td>String</td><td>Y</td><td>日期类型（1：制单时间，2：最后修改时间）</td></tr><tr><td></td><td colspan="2">begcreatedate</td><td>String</td><td>Y</td><td>制单日期起</td></tr><tr><td></td><td colspan="2">endcreatedate</td><td>String</td><td>Y</td><td>制单日期止</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "David",
4. "token": "88361995-1574-4fa2-995a-6ad0c35e5770"
5. },
6. "page": {
7. "page": 1,
8. "limit": 10
9. },
10. "datas": {
11. "datatype": "1",
12. "begcreatedate": "2022-01-01 00:00:00",
13. "endcreatedate": "2022-05-07 10:17:15"
14. }
15. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>Integer</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">count</td><td>Integer</td><td>总条数</td></tr><tr><td colspan="2">data</td><td>JSONArray</td><td></td></tr><tr><td></td><td>pkid</td><td>运单id</td></tr><tr><td></td><td>systemnumber</td><td>String</td><td>系统单号</td></tr><tr><td></td><td>customernumber1</td><td>String</td><td>客户参考号1</td></tr><tr><td></td><td>customernumber2</td><td>String</td><td>客户参考号2</td></tr><tr><td></td><td>waybillnumber</td><td>String</td><td>运单号</td></tr><tr><td></td><td>tracknumber</td><td>String</td><td>转单号</td></tr><tr><td></td><td>fbanumber</td><td>String</td><td>FBAID</td></tr><tr><td></td><td>poanumber</td><td>String</td><td>poanumber</td></tr><tr><td></td><td>channelid</td><td>String</td><td>收货渠道编码</td></tr><tr><td></td><td>channelname</td><td>String</td><td>收货渠道名称</td></tr><tr><td></td><td>countrycode</td><td>String</td><td>目的地编码</td></tr><tr><td></td><td>countryname</td><td>String</td><td>目的地名称</td></tr><tr><td></td><td>number</td><td>Integer</td><td>总件数</td></tr><tr><td></td><td>status</td><td>String</td><td>运单状态编码</td></tr><tr><td></td><td>statusname</td><td>String</td><td>运单状态名称</td></tr><tr><td></td><td>forecastmweight</td><td>decimal(14,3)</td><td>预报材重</td></tr><tr><td></td><td>forecastweight</td><td>decimal(14,3)</td><td>预报实重</td></tr><tr><td></td><td>inmweight</td><td>decimal(14,3)</td><td>收货材重</td></tr><tr><td></td><td>inrweight</td><td>decimal(14,3)</td><td>收货实重</td></tr><tr><td></td><td>inweight</td><td>decimal(14,3)</td><td>收货结算重</td></tr><tr><td></td><td>square</td><td>decimal(14,6)</td><td>方数</td></tr><tr><td></td><td>goodstypecode</td><td>String</td><td>货物类型编码</td></tr><tr><td></td><td>goodstypename</td><td>String</td><td>货物类型名称</td></tr><tr><td></td><td>producttypepkid</td><td>String</td><td>物品类别编码</td></tr><tr><td></td><td>producttypepkname</td><td>String</td><td>物品类别名称</td></tr><tr><td></td><td>totalname</td><td>String</td><td>品名合计</td></tr><tr><td></td><td>totalvalue</td><td>String</td><td>申报价值合计</td></tr><tr><td></td><td>declaretypepkid</td><td>String</td><td>报关类型合计编码</td></tr><tr><td></td><td>declaretypepkname</td><td>String</td><td>报关类型合计名称</td></tr><tr><td></td><td>isinsurance</td><td>Integer</td><td>是否投保</td></tr><tr><td></td><td>insurancetypepkid</td><td>String</td><td>投保类型</td></tr><tr><td></td><td>insurancevalue</td><td>decimal(14,3)</td><td>投保金额</td></tr><tr><td></td><td>insurancecurrency</td><td>String</td><td>投保币别编码</td></tr><tr><td></td><td>insurancecurrencyname</td><td>String</td><td>投保币别名称</td></tr><tr><td></td><td>isbattery</td><td>String</td><td>是否带电</td></tr><tr><td></td><td>ismagnet</td><td>String</td><td>是否带磁</td></tr><tr><td></td><td>isproblem</td><td>String</td><td>是否问题件</td></tr><tr><td></td><td>collectionpayment</td><td>decimal(14,2)</td><td>代收货款</td></tr><tr><td></td><td>collectionpaymentcurrency</td><td>String</td><td>代收货款币别编码</td></tr><tr><td></td><td>collectionpaymentcurrencyname</td><td>String</td><td>代收货款币别名称</td></tr><tr><td></td><td>deductiontype</td><td>Integer</td><td>扣货标志（0：正常，1：自动扣货，2：手动扣货）</td></tr><tr><td></td><td>deductionnote</td><td>String</td><td>扣货说明</td></tr><tr><td></td><td>note</td><td>String</td><td>运单备注</td></tr><tr><td></td><td>pickupstatus</td><td>Integer</td><td>提货状态编码</td></tr><tr><td></td><td>pickupstatusname</td><td>String</td><td>提货状态名称</td></tr><tr><td></td><td>createdate</td><td>String</td><td>制单日期</td></tr><tr><td></td><td>forecastdate</td><td>String</td><td>预报时间</td></tr><tr><td></td><td>receiptdate</td><td>String</td><td>收货时间</td></tr><tr><td></td><td>returndate</td><td>String</td><td>退货时间</td></tr><tr><td></td><td>internettime</td><td>String</td><td>上网时间</td></tr><tr><td></td><td>deliverdate</td><td>String</td><td>签收时间</td></tr><tr><td></td><td>editdate</td><td>String</td><td>最后修改日期</td></tr><tr><td></td><td>receiptbatchnumber</td><td>String</td><td>收货批次号</td></tr><tr><td></td><td>residential</td><td>String</td><td>是否住宅地址</td></tr><tr><td></td><td>fbawarehousecode</td><td>String</td><td>FBA仓码</td></tr><tr><td></td><td>consigneename</td><td>String</td><td>收件人名称</td></tr><tr><td></td><td>consigneecorpname</td><td>String</td><td>收件人公司</td></tr><tr><td></td><td>consigneeaddress1</td><td>String</td><td>收件人地址1</td></tr><tr><td></td><td>consigneeaddress2</td><td>String</td><td>收件人地址2</td></tr><tr><td></td><td>consigneeaddress3</td><td>String</td><td>收件人地址3</td></tr><tr><td></td><td>consigneecity</td><td>String</td><td>收件人城市</td></tr><tr><td></td><td>consigneezipcode</td><td>String</td><td>收件人邮编</td></tr><tr><td></td><td>consigneeprovince</td><td>String</td><td>收件人省州</td></tr><tr><td></td><td>consigneetel</td><td>String</td><td>收件人电话</td></tr><tr><td></td><td>consigneemobile</td><td>String</td><td>收件人手机</td></tr><tr><td></td><td>consigneehousenumber</td><td>String</td><td>收件人门牌号</td></tr><tr><td></td><td>consigneetaxnumber</td><td>String</td><td>收件人税号</td></tr><tr><td></td><td>consigneeemail</td><td>String</td><td>收件人城市</td></tr><tr><td></td><td>consigneecity</td><td>String</td><td>收件人邮箱</td></tr><tr><td></td><td>consigneeaddresstype</td><td>String</td><td>收件地址类型</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "data": \[
4. {
5. "pkid": 47670,
6. "consigneename": "Africa Knight",
7. "consigneetel": "0409750527",
8. "countrycode": "AU",
9. "createdate": "2022-04-27 14:52:28",
10. "goodstypename": "包裹",
11. "insurancecurrency": "",
12. "inrweight": 0.0,
13. "number": 3,
14. "pickupstatusname": "",
15. "deductionnote": "",
16. "producttypename": "",
17. "pickupstatus": "否",
18. "forecastweight": 6.072,
19. "totalvalue": 5.0,
20. "forecastmweight": 105.0,
21. "systemnumber": "SYS220427000190",
22. "countryname": "澳大利亚",
23. "status": "Predicted",
24. "statusname": "已预报",
25. "consigneecity": "Meadowbrook",
26. "square": 0.63,
27. "insurancetypepkid": 0,
28. "consigneeaddresstype": "",
29. "consigneezipcode": "4131",
30. "editdate": "2022-04-27 14:53:58",
31. "consigneeprovince": "QLD",
32. "tracknumber": "PICKUP0886131",
33. "note": "",
34. "declaretypename": "",
35. "inweight": 0.0,
36. "waybillnumber": "34LRU202025903000931501",
37. "consigneecorpname": "",
38. "inmweight": 0.0,
39. "consigneetaxnumber": "",
40. "isinsurance": 2,
41. "consigneemobile": "",
42. "deductiontype": "否",
43. "isbattery": "否",
44. "ismagnet": "否",
45. "producttypepkid": "1",
46. "insurancevalue": 0.0,
47. "receiptbatchnumber": "",
48. "consigneeemail": "africa\_624@hotmail.co.uk",
49. "customernumber2": "",
50. "customernumber1": "SYS220427000190",
51. "collectionpayment": 0.0,
52. "consigneehousenumber": "",
53. "totalname": "\[表带\*1\]",
54. "forecastdate": "2022-04-27 14:54:05",,
55. "channelid": "DW001"
56. "channelname": "大伟测试渠道（勿动）",
57. "isproblem": "否",
58. "goodstypecode": "WPX",
59. "residential": "否",
60. "consigneeaddress3": "",
61. "consigneeaddress1": "ebay:gkczcdr",
62. "consigneeaddress2": "43 Kilsay Crescent"
63. }
64. \],
65. "count": 146
66. }