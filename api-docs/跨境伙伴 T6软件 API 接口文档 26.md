---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=dataPush"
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

数据推送 Data Push

接口说明

通过此接口可推送特定数据给系统。

  

接口地址： **http://www.cntodd.top//api/pushData**

请求方式： **POST**

**推送类目**
- [运单入仓材积信息](http://47.115.60.18/api/?api=dataPush#ordervolume)
- [运单出仓信息](http://47.115.60.18/api/?api=dataPush#orderOuthouse)
- [运单轨迹](http://47.115.60.18/api/?api=dataPush#ordertrack)
- [运单账单](http://47.115.60.18/api/?api=dataPush#orderbill)
- [运单问题工单](http://47.115.60.18/api/?api=dataPush#orderproblem)

公共请求格式

### 请求字段说明

<table><thead><tr><th colspan="3">字段名称</th><th>字段类型</th><th>字段长度</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td></td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td></td><td>Y</td><td>API授权码</td></tr><tr><td colspan="2"></td><td>source</td><td>String</td><td></td><td></td><td>来源，K5/T6</td></tr><tr><td colspan="2"></td><td>sign</td><td>String</td><td></td><td>Y</td><td>加密签名，对data数据MD5加密转大写的加密信息</td></tr><tr><td colspan="3">data</td><td>JSONObject</td><td></td><td></td><td>推送的数据内容</td></tr></tbody></table>

### 请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "c60bf762-01f7-470e-8c8f-acde06c81fed",
4. "sign": "xxx",
5. "source": "t6"
6. },
7. "data": {
8. // 推送的信息内容
9. }
10. }

推送运单材积信息

### 请求data数据内容

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">systemnumber</td><td>String</td><td></td><td>系统单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">waybillnumber</td><td>String</td><td></td><td>运单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">customernumber1</td><td>String</td><td></td><td>客户参考号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">datatype</td><td>String</td><td>Y</td><td>提交数据类型，固定填写 <b>orderVolume</b></td></tr><tr><td colspan="2">volumes</td><td>JSONArray</td><td></td><td>发货材积</td></tr><tr><td></td><td>number</td><td>String</td><td></td><td>箱序号</td></tr><tr><td></td><td>prenum</td><td>int</td><td></td><td>件数</td></tr><tr><td></td><td>prelength</td><td>double</td><td></td><td>长 cm</td></tr><tr><td></td><td>prewidth</td><td>double</td><td></td><td>宽 cm</td></tr><tr><td></td><td>preheight</td><td>double</td><td></td><td>高 cm</td></tr><tr><td></td><td>prerweight</td><td>double</td><td></td><td>单件实重 kg</td></tr><tr><td></td><td>preweight</td><td>double</td><td></td><td>单件结算重 kg</td></tr></tbody></table>

### 完整请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "\*\*\*\*\*\*"
4. },
5. "data": {
6. "systemnumber": "SYS220420000096",
7. "waybillnumber": "9604417255",
8. "customernumber1": "096220615000710",
9. "datatype": "orderVolume",
10. "volumes": \[{
11. "number": "1",
12. "prewidth": 1,
13. "prelength": 1,
14. "preweight": 0.5,
15. "prenum": 1,
16. "preheight": 1,
17. "prerweight": 0.5
18. }\]
19. }
20. }

推送运单出仓信息

### 请求data数据内容

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">systemnumber</td><td>String</td><td></td><td>系统单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">waybillnumber</td><td>String</td><td></td><td>运单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">customernumber1</td><td>String</td><td></td><td>客户参考号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">datatype</td><td>String</td><td>Y</td><td>提交数据类型，固定填写 <b>orderOuthouse</b></td></tr><tr><td colspan="2">tracknumber</td><td>String</td><td>Y</td><td>转单号</td></tr><tr><td colspan="2">childs</td><td>JSONArray</td><td></td><td>子单号</td></tr><tr><td></td><td>systemchildnumber</td><td>String</td><td></td><td>系统子单号</td></tr><tr><td></td><td>childnumber</td><td>int</td><td></td><td>转单子单号</td></tr></tbody></table>

### 完整请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "\*\*\*\*\*\*"
4. },
5. "data": {
6. "systemnumber": "8960230721000037",
7. "waybillnumber": "EV00000001850CN",
8. "customnumber1": "8960230721000037",
9. "datatype": "orderOuthouse",
10. "tracknumber": "EV00000001850CN",
11. "childs": \[
12. {
13. "systemchildnumber": "8960230721000037-1",
14. "childnumber": "EV00000001850CN-1"
15. },
16. {
17. "systemchildnumber": "8960230721000037-2",
18. "childnumber": "EV00000001850CN-2"
19. }
20. \]
21. }
22. }

推送运单轨迹信息

### 请求data数据内容

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">systemnumber</td><td>String</td><td></td><td>系统单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">waybillnumber</td><td>String</td><td></td><td>运单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">customernumber1</td><td>String</td><td></td><td>客户参考号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">datatype</td><td>String</td><td>Y</td><td>提交数据类型，固定填写 <b>orderTrack</b></td></tr><tr><td colspan="2">tracknumber</td><td>String</td><td>Y</td><td>转单号</td></tr><tr><td colspan="2">trackList</td><td>JSONArray</td><td></td><td>轨迹信息</td></tr><tr><td></td><td>trackdate</td><td>String</td><td></td><td>轨迹发生时间</td></tr><tr><td></td><td>trackdateUtc8</td><td>String</td><td></td><td>轨迹发生时间（东八区）</td></tr><tr><td></td><td>location</td><td>String</td><td></td><td>轨迹所在地</td></tr><tr><td></td><td>info</td><td>String</td><td></td><td>轨迹内容</td></tr></tbody></table>

### 完整请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "\*\*\*\*\*\*"
4. },
5. "data": {
6. "systemnumber": "8960230721000037",
7. "waybillnumber": "EV00000001850CN",
8. "customnumber1": "8960230721000037",
9. "datatype": "orderTrack",
10. "trackList": \[
11. {
12. "trackdate": "2023-06-15 00:24:45",
13. "trackdateUtc8": "2023-06-15 00:24:45",
14. "location": "CHICAGO US",
15. "info": "已离开 FedEx 服务站"
16. },
17. {
18. "trackdate": "2023-06-14 17:55:00",
19. "trackdateUtc8": "2023-06-14 17:55:00",
20. "location": "CITY OF INDUSTRY US",
21. "info": "抵达 FedEx 服务站"
22. },
23. {
24. "trackdate": "2023-05-18 23:34:00",
25. "trackdateUtc8": "2023-05-18 23:34:00",
26. "location": "US",
27. "info": "货件信息已发送给 FedEx"
28. }
29. \]
30. }
31. }

推送运单账单信息

### 请求data数据内容

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">systemnumber</td><td>String</td><td></td><td>系统单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">waybillnumber</td><td>String</td><td></td><td>运单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">customernumber1</td><td>String</td><td></td><td>客户参考号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">datatype</td><td>String</td><td>Y</td><td>提交数据类型，固定填写 <b>orderBill</b></td></tr><tr><td colspan="2">sheetList</td><td>JSONArray</td><td></td><td>费用信息</td></tr><tr><td></td><td>sheetid</td><td>String</td><td></td><td>单据编号</td></tr><tr><td></td><td>recbillid</td><td>String</td><td></td><td>对账单批号</td></tr><tr><td></td><td>accountingperiod</td><td>String</td><td></td><td>会计期间</td></tr><tr><td></td><td>costtype</td><td>String</td><td></td><td>费用类型，默认匹配同名费用类型，若系统不存在同名费用类型，使用 <b>代理推送费用</b></td></tr><tr><td></td><td>amount</td><td>double</td><td></td><td>金额</td></tr><tr><td></td><td>amountrmb</td><td>double</td><td></td><td>换算人民币金额</td></tr><tr><td></td><td>currencycode</td><td>double</td><td></td><td>币别， <a href="http://47.115.60.18/api/order/currency">查询币别</a></td></tr><tr><td></td><td>ccyrate</td><td>double</td><td></td><td>汇率</td></tr><tr><td></td><td>ccyratedate</td><td>String</td><td></td><td>汇率时间</td></tr><tr><td></td><td>price</td><td>double</td><td></td><td>单价</td></tr><tr><td></td><td>priceunitnum</td><td>double</td><td></td><td>计价数量</td></tr><tr><td></td><td>priceunit</td><td>String</td><td></td><td>计价单位</td></tr><tr><td></td><td>occurdate</td><td>String</td><td></td><td>发生时间</td></tr><tr><td></td><td>editdate</td><td>String</td><td></td><td>制单时间</td></tr></tbody></table>

### 完整请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "\*\*\*\*\*\*"
4. },
5. "data": {
6. "systemnumber": "8960230721000037",
7. "waybillnumber": "EV00000001850CN",
8. "customnumber1": "8960230721000037",
9. "datatype": "orderBill",
10. "sheetList": \[
11. {
12. "sheetid": "REC230721000001",
13. "recbillid": "CRE230721000001",
14. "accountingperiod": "202307",
15. "costtype": "操作费",
16. "amount": 200,
17. "amountrmb": 200,
18. "currencycode": "RMB",
19. "ccyrate": 1,
20. "ccyratedate": "2023-07-21 11:41:43",
21. "priceunitnum": 20,
22. "price": 10,
23. "priceunit": "orderweight",
24. "editdate": "2023-07-21 14:14:04",
25. "occurdate": "2023-07-21 14:13:42"
26. }
27. \]
28. }
29. }

推送运单问题工单信息

### 请求data数据内容

<table><thead><tr><th colspan="2">字段名称</th><th>字段类型</th><th>是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">systemnumber</td><td>String</td><td></td><td>系统单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">waybillnumber</td><td>String</td><td></td><td>运单号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">customernumber1</td><td>String</td><td></td><td>客户参考号；系统单号、运单号、客户参考号至少提交一个</td></tr><tr><td colspan="2">datatype</td><td>String</td><td>Y</td><td>提交数据类型，固定填写 <b>orderProblem</b></td></tr><tr><td colspan="2">questionId</td><td>int</td><td>Y</td><td>问题件ID</td></tr><tr><td colspan="2">questionType</td><td>String</td><td></td><td>问题件类型</td></tr><tr><td colspan="2">questionDesc</td><td>String</td><td></td><td>问题件问题描述</td></tr><tr><td colspan="2">questionTime</td><td>String</td><td></td><td>问题件创建时间</td></tr><tr><td colspan="2">questionStatus</td><td>String</td><td></td><td>问题件状态（0：未处理；1：已处理）</td></tr></tbody></table>

### 完整请求报文示例

### 请求报文

1. {
2. "authorization": {
3. "token": "\*\*\*\*\*\*"
4. },
5. "data": {
6. "systemnumber": "SYS220117000056",
7. "waybillnumber": "TNT0000016238CN",
8. "customnumber1": "096220615000543",
9. "datatype": "orderProblem",
10. "questionId": 1473,
11. "questionType": "包装破损",
12. "questionDesc": "您好，客户单号为：096220615000543包装破损，内件完好，需重新包装转运，请确认！",
13. "questionTime": "2023-07-17 18:13:45",
14. "questionStatus": "1"
15. }
16. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">msg</td><td>说明信息</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功"
4. }