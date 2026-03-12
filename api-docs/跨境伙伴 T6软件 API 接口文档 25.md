---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=price"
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

查询报价 Price

接口说明

通过此接口可查询指定客户的订单价格信息。

  

接口地址： **http://www.cntodd.top//api/searchPrice**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td>authorization</td><td></td><td></td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td>code</td><td></td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td></td><td>token</td><td></td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td>datas</td><td></td><td></td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td></td><td>dest</td><td></td><td>String</td><td></td><td>Y</td><td>目的地编码，通过调用<span> [查询目的地]</span> 接口获取</td></tr><tr><td></td><td>desttype</td><td></td><td>String</td><td></td><td>Y</td><td>目的地类型， [ country：国家，port：港口，airport：机场 ]</td></tr><tr><td></td><td>volumetype</td><td></td><td>String</td><td></td><td>N</td><td>材积格式， [ lwh：单件材积，lwhs：多件材积 ]</td></tr><tr><td></td><td>volumes</td><td></td><td>JSONArray</td><td></td><td>N</td><td>材积信息， 数组</td></tr><tr><td></td><td></td><td>length</td><td>number</td><td></td><td>N</td><td>单件长</td></tr><tr><td></td><td></td><td>width</td><td>number</td><td></td><td>N</td><td>单件宽</td></tr><tr><td></td><td></td><td>height</td><td>number</td><td></td><td>N</td><td>单件高</td></tr><tr><td></td><td></td><td>weight</td><td>number</td><td></td><td>N</td><td>单件重</td></tr><tr><td></td><td></td><td>piece</td><td>number</td><td></td><td>N</td><td>件数，单件材积时件数设为1</td></tr><tr><td></td><td>weight</td><td></td><td>number</td><td></td><td>Y</td><td>总重量</td></tr><tr><td></td><td>piece</td><td></td><td>number</td><td></td><td>Y</td><td>总件数</td></tr><tr><td></td><td>goodstype</td><td></td><td>String</td><td></td><td>Y</td><td>货物类型 [ WPX：包裹，DOC：文件，PAK：PAK袋 ]</td></tr><tr><td></td><td>channelid</td><td></td><td>String</td><td></td><td>N</td><td>渠道代码；通过调用<span> [查询渠道]</span> 接口获取</td></tr><tr><td></td><td>producttypepkid</td><td></td><td>String</td><td></td><td>N</td><td>物品类别，多个使用逗号(,)分隔；通过调用<span> [获取物品类别]</span> 接口获取</td></tr><tr><td></td><td>city</td><td></td><td>String</td><td></td><td>N</td><td>城市</td></tr><tr><td></td><td>zipcode</td><td></td><td>String</td><td></td><td>N</td><td>邮编</td></tr><tr><td></td><td>fbacode</td><td></td><td>String</td><td></td><td>N</td><td>FBA仓码</td></tr><tr><td></td><td>validate</td><td></td><td>String</td><td></td><td>N</td><td>查价时间，默认当前时间，时间格式：yyyy-MM-dd HH:mm:ss</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. },
6. "datas": {
7. "dest": "US",
8. "desttype": "country",
9. "goodstype": "WPX",
10. "producttype": "1,6",
11. "validate": "2021-05-19 14:29:37",
12. "volumetype": "lwhs",
13. "volumes": \[
14. {
15. "height": "10",
16. "length": "10",
17. "piece": "1",
18. "weight": "10",
19. "width": "10"
20. },
21. {
22. "height": "20",
23. "length": "20",
24. "piece": "3",
25. "weight": "20",
26. "width": "20"
27. }
28. \],
29. "weight": "70.000",
30. "piece": "4",
31. "city": "test",
32. "zipcode": "123"
33. }
34. }

响应数据

### 响应字段说明

<table><thead><tr><th>字段名称</th><td></td><td></td><th>字段说明</th></tr></thead><tbody><tr><td>code</td><td></td><td></td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td>msg</td><td></td><td></td><td>说明信息</td></tr><tr><td>data</td><td></td><td></td><td></td></tr><tr><td></td><td>channel</td><td></td><td>渠道信息</td></tr><tr><td></td><td></td><td>channelid</td><td>渠道编码</td></tr><tr><td></td><td></td><td>channelname</td><td>渠道名称</td></tr><tr><td></td><td></td><td>channelnameen</td><td>渠道英文名</td></tr><tr><td></td><td></td><td>channelnamecn</td><td>渠道中文名</td></tr><tr><td></td><td></td><td>label</td><td>渠道标签</td></tr><tr><td></td><td></td><td>volume</td><td>渠道材积除</td></tr><tr><td></td><td></td><td>aging</td><td>渠道时效</td></tr><tr><td></td><td></td><td>note</td><td>渠道备注</td></tr><tr><td></td><td></td><td>...</td><td>其他一些信息字段</td></tr><tr><td></td><td>channel_productypes</td><td></td><td>渠道支持的物品类别，json数组。若为空表示不限制任何物品类别</td></tr><tr><td></td><td></td><td>code</td><td>物品类别；可通过调用<span>[获取物品类别]</span>接口查看详细信息</td></tr><tr><td></td><td></td><td>channelid</td><td>渠道代码；可通过调用<span>[查询渠道]</span>接口查看详细信息</td></tr><tr><td></td><td>channeltypename</td><td></td><td>承运商</td></tr><tr><td></td><td>shiptype</td><td></td><td>渠道运输类型</td></tr><tr><td></td><td>destName</td><td></td><td>目的地</td></tr><tr><td></td><td>dest_area_name</td><td></td><td>目的地分区名称</td></tr><tr><td></td><td>goodstype</td><td></td><td>货物类型</td></tr><tr><td></td><td>price</td><td></td><td>报价信息</td></tr><tr><td></td><td></td><td>pricepk</td><td>报价ID</td></tr><tr><td></td><td></td><td>pricename</td><td>报价名称</td></tr><tr><td></td><td></td><td>validbegin</td><td>报价起始时间</td></tr><tr><td></td><td></td><td>validend</td><td>报价截止时间</td></tr><tr><td></td><td></td><td>calcflag</td><td>计价类型， 1： 按票计算，2：按件计算</td></tr><tr><td></td><td></td><td>note</td><td>报价备注</td></tr><tr><td></td><td></td><td>...</td><td>其他一些信息字段</td></tr><tr><td></td><td>priceUpdatetime</td><td></td><td>报价最近更新时间</td></tr><tr><td></td><td>totalCost</td><td></td><td>总金额</td></tr><tr><td></td><td>totalCostCcy</td><td></td><td>总金额币别</td></tr><tr><td></td><td>totalCostFormula</td><td></td><td>总金额计算公式</td></tr><tr><td></td><td>weight</td><td></td><td>计费重</td></tr><tr><td></td><td>weightInfos</td><td></td><td>重量计算信息</td></tr><tr><td></td><td></td><td>totalWeight</td><td>总实重</td></tr><tr><td></td><td></td><td>totalFinalWeight</td><td>总结算重</td></tr><tr><td></td><td></td><td>weight</td><td>计费重</td></tr><tr><td></td><td></td><td>weightFormula</td><td>计费重计算公式</td></tr><tr><td></td><td></td><td>totalPiece</td><td>总件数</td></tr><tr><td></td><td></td><td>totalVolume</td><td>总材积</td></tr><tr><td></td><td></td><td>m3</td><td>方数</td></tr><tr><td></td><td>tranCost</td><td></td><td>运费</td></tr><tr><td></td><td>tranCostUnitprice</td><td></td><td>单价，运费除以计费重</td></tr><tr><td></td><td>tranCostCcy</td><td></td><td>运费币别</td></tr><tr><td></td><td>trancostCalcDetail</td><td></td><td>数组，运费计算细节，按件计算的每个单件运费，按票的为总体运费</td></tr><tr><td></td><td></td><td>calcFormula</td><td>计算公式</td></tr><tr><td></td><td></td><td>tranCost</td><td>计算运费</td></tr><tr><td></td><td></td><td>calcWeight</td><td>计价重量</td></tr><tr><td></td><td></td><td>calcNum</td><td>计价数量</td></tr><tr><td></td><td></td><td>unitprice</td><td>单价， 运费除以数量</td></tr><tr><td></td><td></td><td>priceWeightInfos</td><td>报价重量段， 计价重量匹配的重量段报价数据信息， 详见<a href="http://47.115.60.18/api/?api=price#priceWeightInfos">priceWeightInfos节点</a></td></tr><tr><td></td><td>fuelCost</td><td></td><td>燃油费, 费用币别同运费币别</td></tr><tr><td></td><td>fuelCostRate</td><td></td><td>燃油费率</td></tr><tr><td></td><td>costList</td><td></td><td>其他费用，json数组</td></tr><tr><td></td><td></td><td>costtype</td><td>费用类型</td></tr><tr><td></td><td></td><td>amount</td><td>费用金额</td></tr><tr><td></td><td></td><td>ccy</td><td>币别</td></tr><tr><td></td><td></td><td>formula</td><td>计算公式</td></tr><tr><th colspan="4">priceWeightInfos节点， json数组</th></tr><tr><td></td><td></td><td>weightname</td><td>重量段名称</td></tr><tr><td></td><td></td><td>type</td><td>重量段类型。1：单价; 2：金额； 3：首重价格； 4：续重价格；5：续首重价格</td></tr><tr><td></td><td></td><td>priceWeightType</td><td>报价计算方式</td></tr><tr><td></td><td></td><td>goodstype</td><td>重量段包裹类型</td></tr><tr><td></td><td></td><td>lowweight</td><td>最低重量， 单位KG</td></tr><tr><td></td><td></td><td>highweight</td><td>最高重量， 单位KG</td></tr><tr><td></td><td></td><td>unit</td><td>单位重量， 单位KG</td></tr><tr><td></td><td></td><td>calcpricedata</td><td>报价计算金额</td></tr><tr><td></td><td></td><td>calcformula</td><td>报价计算公式</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "msg": "success",
3. "code": 0,
4. "data": \[
5. {
6. "dest\_area\_name": "1区",
7. "destName": "美国",
8. "costList": \[\],
9. "channeltypecode": "Ocean Shipp",
10. "channel": {
11. "volume": "1000000",
12. "channelname": "YR美国海运收货",
13. "channelid": "yrhy"
14. },
15. "weightInfos": {
16. "totalVolume": "0.025",
17. "totalFinalWeight": "70",
18. "totalPiece": "4",
19. "m3": "0.025000",
20. "totalWeight": "70",
21. "weightFormula": "如果 结算重 < 21\\n那么 返回 向上进位(结算重,0.5)\\n否则 返回 向上进位(结算重,1)"
22. },
23. "weight": "70",
24. "shiptype": "专线",
25. "fuelCostRate": "含燃油",
26. "channel\_productypes": \[
27. {
28. "code": 1,
29. "channelid": "yrhy"
30. }
31. \],
32. "unitprice": null,
33. "priceAging": "",
34. "channeltypename": "海运",
35. "trancostCalcDetail": \[
36. {
37. "calcFormula": "70\*11.5",
38. "realTransUnitprice": 11.5,
39. "tranCost": 805.0,
40. "priceWeightInfos": \[
41. {
42. "calcpriceweight": 70.0,
43. "unit": 1.0,
44. "highweight": 99.0,
45. "lowweight": 0.0,
46. "serialid": 1,
47. "calcformula": "70\*11.5",
48. "priceWeightType": "单价",
49. "pricepk": 162,
50. "type": 1,
51. "weightname": "21-99",
52. "goodstype": "WPX",
53. "calcpricedata": "11.5"
54. }
55. \],
56. "unitprice": 11.5,
57. "calcNum": 1,
58. "calcWeight": 70.0
59. }
60. \],
61. "priceUpdatetime": "2022-02-21 14:42:40",
62. "price": {
63. "note": "",
64. "pricename": "YR美国海运收货\_20210323164359",
65. "ccycode": "RMB",
66. "pricepk": 162,
67. "calcflag": "1"
68. },
69. "totalCostFormula": null,
70. "totalCostCcy": "RMB",
71. "tranCost": 805.0,
72. "tranCostCcy": "RMB",
73. "goodstype": "包裹",
74. "totalCost": 805.0,
75. "fuelCost": null
76. }
77. \]
78. }