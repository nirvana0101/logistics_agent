---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=searchChannelPrice"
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

运费试算 searchChannelPrice

接口说明

通过此接口可实现试算指定渠道价格

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址

运费试算： **http://www.cntodd.top//api/searchChannelPrice**

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3" style="width:220px;">字段名称</th><th style="width:80px;">字段类型</th><th style="width:60px;">字段长度</th><th style="width:60px;">是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td>接口效验信息</td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONArray</td><td></td><td></td><td>本次提交数据集</td></tr><tr><td></td><td colspan="2">order</td><td>JSONObject</td><td></td><td></td><td>运费试算数据</td></tr><tr><td></td><td></td><td>channelid</td><td>String</td><td>20</td><td>Y</td><td>运费试算渠道</td></tr><tr><td></td><td></td><td>customernumber1</td><td>String</td><td>50</td><td>Y</td><td>客户参考号1</td></tr><tr><td></td><td></td><td>customernumber2</td><td>String</td><td>50</td><td></td><td>客户参考号2</td></tr><tr><td></td><td></td><td>fbanumber</td><td>String</td><td>50</td><td></td><td>FBA ID</td></tr><tr><td></td><td></td><td>number</td><td>Integer</td><td></td><td>Y</td><td>总件数</td></tr><tr><td></td><td></td><td>isbattery</td><td>Integer</td><td></td><td>Y</td><td>是否带电(1：带电，2：不带电)</td></tr><tr><td></td><td></td><td>isinsurance</td><td>Integer</td><td></td><td></td><td>是否投保(1：投保，2：不投保)</td></tr><tr><td></td><td></td><td>insurancevalue</td><td>Double</td><td></td><td></td><td>投保金额, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>insurancetypepkid</td><td>Integer</td><td></td><td></td><td>投保类型 通过调用<span> [ 查询投保类型 ] </span>接口获取, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>insurancecurrency</td><td>String</td><td></td><td></td><td>投保币别 通过调用<span> [ 查询币别 ] </span>接口获取, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>forecastweight</td><td>Double</td><td></td><td>Y</td><td>预报总重量(KG)</td></tr><tr><td></td><td></td><td>forecastsquare</td><td>Double</td><td></td><td></td><td>预报方数</td></tr><tr><td></td><td></td><td>packagetypecode</td><td>String</td><td>1</td><td></td><td>包裹类型 [ G：礼品，C：商品货样，D：文件，O：其它 ]</td></tr><tr><td></td><td></td><td>goodstypecode</td><td>String</td><td>3</td><td></td><td>货物类型 [ WPX：包裹，DOC：文件，PAK：PAK袋 ]</td></tr><tr><td></td><td></td><td>declaretypepkid</td><td>Integer</td><td></td><td></td><td>报关类型 通过调用<span> [ 查询报关类型 ] </span>接口获取</td></tr><tr><td></td><td></td><td>termsofsalecode</td><td>String</td><td>3</td><td></td><td>销售条款 通过调用<span> [ 查询销售条款 ] </span>接口获取</td></tr><tr><td></td><td></td><td>exportreasoncode</td><td>String</td><td>20</td><td></td><td>出口原因 通过调用<span> [ 查询出口原因 ] </span>接口获取</td></tr><tr><td></td><td></td><td>producttypepkid</td><td>String</td><td>20</td><td></td><td>物品类别 通过调用<span> [ 查询物品类别 ] </span>接口获取</td></tr><tr><td></td><td></td><td>feepaytype</td><td>String</td><td>2</td><td></td><td>运费支付方式 [ CC：到付，PP：预付，TP：第三方 ]</td></tr><tr><td></td><td></td><td>feepayname</td><td>String</td><td>100</td><td></td><td>运费支付公司或名称</td></tr><tr><td></td><td></td><td>feepayaccountnumber</td><td>String</td><td>50</td><td></td><td>运费支付账号</td></tr><tr><td></td><td></td><td>feepaycountrycode</td><td>String</td><td>5</td><td></td><td>运费支付账号对应国家</td></tr><tr><td></td><td></td><td>feepaypostcode</td><td>String</td><td>20</td><td></td><td>运费支付账号对应邮编</td></tr><tr><td></td><td></td><td>taxpaytype</td><td>String</td><td>2</td><td></td><td>税金支付方式 [ CC：到付，PP：预付，TP：第三方 ]</td></tr><tr><td></td><td></td><td>taxpayname</td><td>String</td><td>100</td><td></td><td>税金支付公司或名称</td></tr><tr><td></td><td></td><td>taxpayaccountnumber</td><td>String</td><td>50</td><td></td><td>税金支付账号</td></tr><tr><td></td><td></td><td>taxpaycountrycode</td><td>String</td><td>5</td><td></td><td>税金支付账号对应国家</td></tr><tr><td></td><td></td><td>taxpayzipcode</td><td>String</td><td>20</td><td></td><td>税金支付账号对应邮编</td></tr><tr><td></td><td></td><td>note</td><td>String</td><td>255</td><td></td><td>运单备注</td></tr><tr><td></td><td></td><td>countrycode</td><td>String</td><td>2</td><td>Y</td><td>收件人国家编码</td></tr><tr><td></td><td></td><td>fbawarehousecode</td><td>String</td><td>20</td><td></td><td>FBA仓码</td></tr><tr><td></td><td></td><td>consigneeaddresstype</td><td>String</td><td>20</td><td></td><td>收件人地址类型</td></tr><tr><td></td><td></td><td>consigneename</td><td>String</td><td>100</td><td>Y</td><td>收件人名称</td></tr><tr><td></td><td></td><td>consigneecorpname</td><td>String</td><td>100</td><td></td><td>收件人公司</td></tr><tr><td></td><td></td><td>consigneeaddress1</td><td>String</td><td>100</td><td>Y</td><td>收件人地址1</td></tr><tr><td></td><td></td><td>consigneeaddress2</td><td>String</td><td>100</td><td></td><td>收件人地址2</td></tr><tr><td></td><td></td><td>consigneeaddress3</td><td>String</td><td>100</td><td></td><td>收件人地址3</td></tr><tr><td></td><td></td><td>consigneecity</td><td>String</td><td>50</td><td>Y</td><td>收件人城市</td></tr><tr><td></td><td></td><td>consigneezipcode</td><td>String</td><td>10</td><td>Y</td><td>收件人邮编</td></tr><tr><td></td><td></td><td>consigneeprovince</td><td>String</td><td>50</td><td>Y</td><td>收件人省州</td></tr><tr><td></td><td></td><td>consigneearea</td><td>String</td><td>50</td><td></td><td>收件人区</td></tr><tr><td></td><td></td><td>consigneetel</td><td>String</td><td>50</td><td></td><td>收件人电话</td></tr><tr><td></td><td></td><td>consigneemobile</td><td>String</td><td>50</td><td></td><td>收件人手机</td></tr><tr><td></td><td></td><td>consigneehousenumber</td><td>String</td><td>20</td><td></td><td>收件人门牌号</td></tr><tr><td></td><td></td><td>consigneetaxnumber</td><td>String</td><td>50</td><td></td><td>收件人税号</td></tr><tr><td></td><td></td><td>consigneeemail</td><td>String</td><td>50</td><td></td><td>收件人邮箱</td></tr><tr><td></td><td></td><td>senderaddresstype</td><td>String</td><td>20</td><td></td><td>寄件人地址类型</td></tr><tr><td></td><td></td><td>sendercountrycode</td><td>String</td><td>2</td><td></td><td>寄件人国家编码</td></tr><tr><td></td><td></td><td>sendername</td><td>String</td><td>100</td><td></td><td>寄件人名称</td></tr><tr><td></td><td></td><td>sendercorpname</td><td>String</td><td>100</td><td></td><td>寄件人公司</td></tr><tr><td></td><td></td><td>senderaddress1</td><td>String</td><td>100</td><td></td><td>寄件人地址1</td></tr><tr><td></td><td></td><td>senderaddress2</td><td>String</td><td>100</td><td></td><td>寄件人地址2</td></tr><tr><td></td><td></td><td>senderaddress3</td><td>String</td><td>100</td><td></td><td>寄件人地址3</td></tr><tr><td></td><td></td><td>sendercity</td><td>String</td><td>50</td><td></td><td>寄件人城市</td></tr><tr><td></td><td></td><td>senderzipcode</td><td>String</td><td>10</td><td></td><td>寄件人邮编</td></tr><tr><td></td><td></td><td>senderprovince</td><td>String</td><td>50</td><td></td><td>寄件人省州</td></tr><tr><td></td><td></td><td>senderarea</td><td>String</td><td>50</td><td></td><td>寄件人区</td></tr><tr><td></td><td></td><td>sendertel</td><td>String</td><td>50</td><td></td><td>寄件人电话</td></tr><tr><td></td><td></td><td>sendermobile</td><td>String</td><td>50</td><td></td><td>寄件人手机</td></tr><tr><td></td><td></td><td>sendetaxnumber</td><td>String</td><td>50</td><td></td><td>寄件人税号</td></tr><tr><td></td><td></td><td>notifyname</td><td>String</td><td>100</td><td></td><td>另通知人/进口商名称</td></tr><tr><td></td><td></td><td>notifycorpname</td><td>String</td><td>100</td><td></td><td>另通知人/进口商公司</td></tr><tr><td></td><td></td><td>notifycountrycode</td><td>String</td><td>5</td><td></td><td>另通知人/进口商国家</td></tr><tr><td></td><td></td><td>notifyaddress1</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址1</td></tr><tr><td></td><td></td><td>notifyaddress2</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址2</td></tr><tr><td></td><td></td><td>notifyaddress3</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址3</td></tr><tr><td></td><td></td><td>notifycity</td><td>String</td><td>100</td><td></td><td>另通知人/进口商城市</td></tr><tr><td></td><td></td><td>notifyzipcode</td><td>String</td><td>20</td><td></td><td>另通知人/进口商邮编</td></tr><tr><td></td><td></td><td>notifyprovince</td><td>String</td><td>100</td><td></td><td>另通知人/进口商省州</td></tr><tr><td></td><td></td><td>notifytel</td><td>String</td><td>50</td><td></td><td>另通知人/进口商电话</td></tr><tr><td></td><td></td><td>notifymoble</td><td>String</td><td>50</td><td></td><td>另通知人/进口商手机</td></tr><tr><td></td><td></td><td>notifyfax</td><td>String</td><td>50</td><td></td><td>另通知人/进口商传真</td></tr><tr><td></td><td></td><td>notifytaxnumber</td><td>String</td><td>50</td><td></td><td>另通知人/进口商税号</td></tr><tr><td></td><td></td><td>notifyemail</td><td>String</td><td>50</td><td></td><td>另通知人/进口商邮箱</td></tr><tr><td></td><td></td><td>vatnumber</td><td>String</td><td>50</td><td></td><td>VAT/税号</td></tr><tr><td></td><td></td><td>eorinumber</td><td>String</td><td>50</td><td></td><td>EORI/企业号</td></tr><tr><td></td><td></td><td>vatcorpname</td><td>String</td><td>100</td><td></td><td>VAT公司名称</td></tr><tr><td></td><td></td><td>vataddress</td><td>String</td><td>200</td><td></td><td>VAT公司地址</td></tr><tr><td></td><td></td><td>residential</td><td>String</td><td>1</td><td></td><td>是否住宅地址（0：否，1：是）</td></tr><tr><td></td><td colspan="2">volumes</td><td>JSONArray</td><td></td><td></td><td>材积信息<span style="color:red;">（传入该节点以下字段都必须传入）</span></td></tr><tr><td></td><td></td><td>customerchildnumber</td><td>String</td><td>50</td><td></td><td>客户子单号</td></tr><tr><td></td><td></td><td>prenum</td><td>Integer</td><td></td><td></td><td>件数</td></tr><tr><td></td><td></td><td>prelength</td><td>Double</td><td></td><td></td><td>长(CM)</td></tr><tr><td></td><td></td><td>prewidth</td><td>Double</td><td></td><td></td><td>宽(CM)</td></tr><tr><td></td><td></td><td>preheight</td><td>Double</td><td></td><td></td><td>高(CM)</td></tr><tr><td></td><td></td><td>prerweight</td><td>Double</td><td></td><td></td><td>单件重量(KG)</td></tr><tr><td></td><td colspan="2">items</td><td>JSONArray</td><td></td><td></td><td>物品信息</td></tr><tr><td></td><td></td><td>skucode</td><td>String</td><td>50</td><td></td><td>商品SKU</td></tr><tr><td></td><td></td><td>cnname</td><td>String</td><td>100</td><td></td><td>物品中文名</td></tr><tr><td></td><td></td><td>enname</td><td>String</td><td>100</td><td></td><td>物品英文名</td></tr><tr><td></td><td></td><td>weight</td><td>Double</td><td></td><td></td><td>净重(KG)</td></tr><tr><td></td><td></td><td>mweight</td><td>Double</td><td></td><td></td><td>毛重(KG)</td></tr><tr><td></td><td></td><td>quantity</td><td>Integer</td><td></td><td></td><td>数量</td></tr><tr><td></td><td></td><td>quantityunit</td><td>String</td><td>10</td><td></td><td>数量单位</td></tr><tr><td></td><td></td><td>price</td><td>Double</td><td></td><td></td><td>申报单价</td></tr><tr><td></td><td></td><td>declarecurrency</td><td>String</td><td>10</td><td></td><td>申报币别</td></tr><tr><td></td><td></td><td>hscode</td><td>String</td><td>50</td><td></td><td>海关编码</td></tr><tr><td></td><td></td><td>destinationhscode</td><td>String</td><td>50</td><td></td><td>目的地海关编码</td></tr><tr><td></td><td></td><td>norms</td><td>String</td><td>50</td><td></td><td>规格</td></tr><tr><td></td><td></td><td>enusage</td><td>String</td><td>100</td><td></td><td>用途(英文)</td></tr><tr><td></td><td></td><td>enmaterial</td><td>String</td><td>100</td><td></td><td>材质(英文)</td></tr><tr><td></td><td></td><td>salesllink</td><td>String</td><td>200</td><td></td><td>销售链接</td></tr><tr><td></td><td></td><td>origin</td><td>String</td><td>20</td><td></td><td>产地</td></tr><tr><td></td><td></td><td>brand</td><td>String</td><td>50</td><td></td><td>品牌</td></tr><tr><td></td><td></td><td>model</td><td>String</td><td>50</td><td></td><td>型号</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "code": "KJHB",
4. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed"
5. },
6. "datas": \[
7. {
8. "order": {
9. "channelid": "HK\_TNT",
10. "customernumber1": "T620200611-1001",
11. "customernumber2": "",
12. "number": "1",
13. "isbattery": "0",
14. "isinsurance": "0",
15. "forecastweight": "1.54",
16. "packagetypecode": "O",
17. "goodstypecode": "WPX",
18. "countrycode": "RU",
19. "consigneename": "Nwabisa Mkaka",
20. "consigneecorpname": "Nwabisa Mkaka",
21. "consigneeaddress1": "nah Iskan 2 Khamis",
22. "consigneeaddress2": "Mushait 62444-8888",
23. "consigneeaddress3": "",
24. "consigneecity": "Khamis Mushait",
25. "consigneezipcode": "13958",
26. "consigneeprovince": "Asir",
27. "consigneetel": "546102083",
28. "consigneemobile": "546102083",
29. "consigneehousenumber": "A306",
30. "consigneetaxnumber": "A068-02",
31. "consigneeemail": "admin@Nwabisa.com"
32. },
33. "volumes": \[
34. {
35. "customerchildnumber": "CH-85120-1001",
36. "prenum": "5",
37. "prewidth": "50",
38. "prelength": "50",
39. "preheight": "50",
40. "prerweight": "15.55"
41. }
42. \],
43. "items": \[
44. {
45. "skucode": "PK-08-001",
46. "cnname": "手机壳",
47. "enname": "iphone case",
48. "hscode": "PK896732",
49. "quantity": "10",
50. "quantityunit": "PCS",
51. "price": "5.87",
52. "declarecurrency": "USD",
53. "weight": "1.15",
54. "origin": "CN",
55. "model": "P40",
56. "note": "华为 P40 手机壳",
57. "material": "http://xxx.xxx.xxx",
58. "brand": "华为",
59. "usage": ""
60. }
61. \]
62. }
63. \]
64. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">msg</td><td>说明信息</td></tr><tr><td colspan="2">data</td><td></td></tr><tr><td></td><td>code</td><td>成功 0：表示成功，-1：表示失败</td></tr><tr><td></td><td>msg</td><td>说明信息</td></tr><tr><td></td><td>amount</td><td>总费用</td></tr><tr><td></td><td>details</td><td>费用明细</td></tr><tr><td></td><td style="padding-left:30px;">amount</td><td>费用</td></tr><tr><td></td><td style="padding-left:30px;">code</td><td>币别代码</td></tr><tr><td></td><td style="padding-left:30px;">name</td><td>币别名称</td></tr><tr><td></td><td style="padding-left:30px;">type</td><td>费用名称</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功",
4. "data": \[
5. {
6. "code": 0,
7. "msg": "成功",
8. "amount": 317.75,
9. "details": \[
10. {
11. "amount": 215.92,
12. "code": "RMB",
13. "name": "人民币",
14. "type": "运费"
15. },
16. {
17. "amount": 15.0,
18. "code": "USD",
19. "name": "美元",
20. "type": "产品费"
21. }
22. \]
23. }
24. \]
25. }