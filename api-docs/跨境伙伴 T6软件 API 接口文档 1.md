---
title: "跨境伙伴 T6软件 API 接口文档"
source: "http://47.115.60.18/api/doc?api=createFbaOrder"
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

Fba批量下单 Create Fba Order

接口说明

通过此接口可实现客户批量提交订单数据下单到系统。

重要提示：系统需包含上下游板块，否则无法正常使用该接口。

  

接口地址

下单到草稿： **http://www.cntodd.top//api/order/createFba** (注意：如果提交的运单客户参考号1系统中已存在且状态为草稿则修改原运单)

下单到预报： **http://www.cntodd.top//api/order/createFbaForecast** (注意：如果提交的运单客户参考号1系统中已存在则不允许重复提交)

请求方式： **POST**

请求参数

### 请求字段说明

<table><thead><tr><th colspan="3" style="width:230px;">字段名称</th><th style="width:80px;">字段类型</th><th style="width:60px;">字段长度</th><th style="width:60px;">是否必需</th><th>字段说明</th></tr></thead><tbody><tr><td colspan="3">authorization</td><td>JSONObject</td><td></td><td></td><td>接口效验信息</td></tr><tr><td colspan="2" style="width:10px;"></td><td>code</td><td>String</td><td>5-20</td><td>Y</td><td>客户编码</td></tr><tr><td colspan="2"></td><td>token</td><td>String</td><td>50</td><td>Y</td><td>API授权码</td></tr><tr><td colspan="3">datas</td><td>JSONArray</td><td></td><td></td><td>本次提交数据集</td></tr><tr><td></td><td colspan="2">order</td><td>JSONObject</td><td></td><td></td><td>每个运单数据</td></tr><tr><td></td><td></td><td>channelid</td><td>String</td><td>20</td><td>Y</td><td>收货渠道</td></tr><tr><td></td><td></td><td>customernumber1</td><td>String</td><td>50</td><td>Y</td><td>客户参考号1</td></tr><tr><td></td><td></td><td>customernumber2</td><td>String</td><td>50</td><td></td><td>客户参考号2</td></tr><tr><td></td><td></td><td>fbanumber</td><td>String</td><td>50</td><td></td><td>FBA ID</td></tr><tr><td></td><td></td><td>poanumber</td><td>String</td><td>50</td><td></td><td>POANumber</td></tr><tr><td></td><td></td><td>number</td><td>Integer</td><td></td><td>Y</td><td>总件数</td></tr><tr><td></td><td></td><td>forecastweight</td><td>Double</td><td></td><td>Y</td><td>预报总重量(KG)</td></tr><tr><td></td><td></td><td>forecastsquare</td><td>Double</td><td></td><td></td><td>预报方数</td></tr><tr><td></td><td></td><td>isbattery</td><td>Integer</td><td></td><td>Y</td><td>是否带电(0：否，1：是)</td></tr><tr><td></td><td></td><td>ismagnet</td><td>Integer</td><td></td><td>Y</td><td>是否带磁(0：否，1：是)</td></tr><tr><td></td><td></td><td>isliquid</td><td>Integer</td><td></td><td>Y</td><td>是否液体(0：否，1：是)</td></tr><tr><td></td><td></td><td>ispowder</td><td>Integer</td><td></td><td>Y</td><td>是否粉末(0：否，1：是)</td></tr><tr><td></td><td></td><td>packagetypecode</td><td>String</td><td>1</td><td></td><td>包裹类型 [ G：礼品，C：商品货样，D：文件，O：其它 ]</td></tr><tr><td></td><td></td><td>goodstypecode</td><td>String</td><td>3</td><td></td><td>货物类型 [ WPX：包裹，DOC：文件，PAK：PAK袋 ]</td></tr><tr><td></td><td></td><td>isinsurance</td><td>Integer</td><td></td><td></td><td>是否投保(0：否，1：是)</td></tr><tr><td></td><td></td><td>insurancevalue</td><td>Double</td><td></td><td></td><td>投保金额, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>insurancetypepkid</td><td>Integer</td><td></td><td></td><td>投保类型 通过调用<span> [ 查询投保类型 ] </span>接口获取, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>insurancecurrency</td><td>String</td><td></td><td></td><td>投保币别 通过调用<span> [ 查询币别 ] </span>接口获取, <span style="color:red;">投保则必需</span></td></tr><tr><td></td><td></td><td>declaretypepkid</td><td>Integer</td><td></td><td></td><td>报关类型 通过调用<span> [ 查询报关类型 ] </span>接口获取</td></tr><tr><td></td><td></td><td>customstype</td><td>String</td><td></td><td></td><td>清关方式 通过调用<span> [ 查询清关方式 ] </span>接口获取</td></tr><tr><td></td><td></td><td>termsofsalecode</td><td>String</td><td>3</td><td></td><td>销售条款 通过调用<span> [ 查询销售条款 ] </span>接口获取</td></tr><tr><td></td><td></td><td>exportreasoncode</td><td>String</td><td>20</td><td></td><td>出口原因 通过调用<span> [ 查询出口原因 ] </span>接口获取</td></tr><tr><td></td><td></td><td>producttypepkid</td><td>String</td><td>20</td><td></td><td>物品类别 通过调用<span> [ 查询物品类别 ] </span>接口获取</td></tr><tr><td></td><td></td><td>feepaytype</td><td>String</td><td>2</td><td></td><td>运费支付方式 [ CC：到付，PP：预付，TP：第三方 ]</td></tr><tr><td></td><td></td><td>feepayname</td><td>String</td><td>100</td><td></td><td>运费支付公司或名称</td></tr><tr><td></td><td></td><td>feepayaccountnumber</td><td>String</td><td>50</td><td></td><td>运费支付账号</td></tr><tr><td></td><td></td><td>feepaycountrycode</td><td>String</td><td>5</td><td></td><td>运费支付账号对应国家</td></tr><tr><td></td><td></td><td>feepaypostcode</td><td>String</td><td>20</td><td></td><td>运费支付账号对应邮编</td></tr><tr><td></td><td></td><td>taxpaytype</td><td>String</td><td>2</td><td></td><td>税金支付方式 [ CC：到付，PP：预付，TP：第三方 ]</td></tr><tr><td></td><td></td><td>taxpayname</td><td>String</td><td>100</td><td></td><td>税金支付公司或名称</td></tr><tr><td></td><td></td><td>taxpayaccountnumber</td><td>String</td><td>50</td><td></td><td>税金支付账号</td></tr><tr><td></td><td></td><td>taxpaycountrycode</td><td>String</td><td>5</td><td></td><td>税金支付账号对应国家</td></tr><tr><td></td><td></td><td>taxpayzipcode</td><td>String</td><td>20</td><td></td><td>税金支付账号对应邮编</td></tr><tr><td></td><td></td><td>note</td><td>String</td><td>255</td><td></td><td>运单备注</td></tr><tr><td></td><td></td><td>othernote</td><td>String</td><td>255</td><td></td><td>其他备注</td></tr><tr><td></td><td></td><td>countrycode</td><td>String</td><td>2</td><td>Y</td><td>收件人国家编码</td></tr><tr><td></td><td></td><td>fbawarehousecode</td><td>String</td><td>20</td><td></td><td>FBA仓码</td></tr><tr><td></td><td></td><td>consigneeaddresstype</td><td>String</td><td>20</td><td></td><td>收件人地址类型</td></tr><tr><td></td><td></td><td>consigneename</td><td>String</td><td>100</td><td>Y</td><td>收件人名称</td></tr><tr><td></td><td></td><td>consigneecorpname</td><td>String</td><td>100</td><td></td><td>收件人公司</td></tr><tr><td></td><td></td><td>consigneeaddress1</td><td>String</td><td>100</td><td>Y</td><td>收件人地址1</td></tr><tr><td></td><td></td><td>consigneeaddress2</td><td>String</td><td>100</td><td></td><td>收件人地址2</td></tr><tr><td></td><td></td><td>consigneeaddress3</td><td>String</td><td>100</td><td></td><td>收件人地址3</td></tr><tr><td></td><td></td><td>consigneecity</td><td>String</td><td>50</td><td>Y</td><td>收件人城市</td></tr><tr><td></td><td></td><td>consigneezipcode</td><td>String</td><td>10</td><td>Y</td><td>收件人邮编</td></tr><tr><td></td><td></td><td>consigneeprovince</td><td>String</td><td>50</td><td>Y</td><td>收件人省州</td></tr><tr><td></td><td></td><td>consigneearea</td><td>String</td><td>50</td><td></td><td>收件人区</td></tr><tr><td></td><td></td><td>consigneetel</td><td>String</td><td>50</td><td></td><td>收件人电话</td></tr><tr><td></td><td></td><td>consigneemobile</td><td>String</td><td>50</td><td></td><td>收件人手机</td></tr><tr><td></td><td></td><td>consigneehousenumber</td><td>String</td><td>20</td><td></td><td>收件人门牌号</td></tr><tr><td></td><td></td><td>consigneetaxnumber</td><td>String</td><td>50</td><td></td><td>收件人税号</td></tr><tr><td></td><td></td><td>consigneeemail</td><td>String</td><td>50</td><td></td><td>收件人邮箱</td></tr><tr><td></td><td></td><td>senderaddresstype</td><td>String</td><td>20</td><td></td><td>寄件人地址类型</td></tr><tr><td></td><td></td><td>sendercountrycode</td><td>String</td><td>2</td><td></td><td>寄件人国家编码</td></tr><tr><td></td><td></td><td>sendername</td><td>String</td><td>100</td><td></td><td>寄件人名称</td></tr><tr><td></td><td></td><td>sendercorpname</td><td>String</td><td>100</td><td></td><td>寄件人公司</td></tr><tr><td></td><td></td><td>senderaddress1</td><td>String</td><td>100</td><td></td><td>寄件人地址1</td></tr><tr><td></td><td></td><td>senderaddress2</td><td>String</td><td>100</td><td></td><td>寄件人地址2</td></tr><tr><td></td><td></td><td>senderaddress3</td><td>String</td><td>100</td><td></td><td>寄件人地址3</td></tr><tr><td></td><td></td><td>sendercity</td><td>String</td><td>50</td><td></td><td>寄件人城市</td></tr><tr><td></td><td></td><td>senderzipcode</td><td>String</td><td>10</td><td></td><td>寄件人邮编</td></tr><tr><td></td><td></td><td>senderprovince</td><td>String</td><td>50</td><td></td><td>寄件人省州</td></tr><tr><td></td><td></td><td>senderarea</td><td>String</td><td>50</td><td></td><td>寄件人区</td></tr><tr><td></td><td></td><td>sendertel</td><td>String</td><td>50</td><td></td><td>寄件人电话</td></tr><tr><td></td><td></td><td>sendermobile</td><td>String</td><td>50</td><td></td><td>寄件人手机</td></tr><tr><td></td><td></td><td>sendetaxnumber</td><td>String</td><td>50</td><td></td><td>寄件人税号</td></tr><tr><td></td><td></td><td>senderemail</td><td>String</td><td>50</td><td></td><td>寄件人邮箱</td></tr><tr><td></td><td></td><td>notifyname</td><td>String</td><td>100</td><td></td><td>另通知人/进口商名称</td></tr><tr><td></td><td></td><td>notifycorpname</td><td>String</td><td>100</td><td></td><td>另通知人/进口商公司</td></tr><tr><td></td><td></td><td>notifycountrycode</td><td>String</td><td>5</td><td></td><td>另通知人/进口商国家</td></tr><tr><td></td><td></td><td>notifyaddress1</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址1</td></tr><tr><td></td><td></td><td>notifyaddress2</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址2</td></tr><tr><td></td><td></td><td>notifyaddress3</td><td>String</td><td>100</td><td></td><td>另通知人/进口商地址3</td></tr><tr><td></td><td></td><td>notifycity</td><td>String</td><td>100</td><td></td><td>另通知人/进口商城市</td></tr><tr><td></td><td></td><td>notifyzipcode</td><td>String</td><td>20</td><td></td><td>另通知人/进口商邮编</td></tr><tr><td></td><td></td><td>notifyprovince</td><td>String</td><td>100</td><td></td><td>另通知人/进口商省州</td></tr><tr><td></td><td></td><td>notifytel</td><td>String</td><td>50</td><td></td><td>另通知人/进口商电话</td></tr><tr><td></td><td></td><td>notifymoble</td><td>String</td><td>50</td><td></td><td>另通知人/进口商手机</td></tr><tr><td></td><td></td><td>notifyfax</td><td>String</td><td>50</td><td></td><td>另通知人/进口商传真</td></tr><tr><td></td><td></td><td>notifytaxnumber</td><td>String</td><td>50</td><td></td><td>另通知人/进口商税号</td></tr><tr><td></td><td></td><td>notifyemail</td><td>String</td><td>50</td><td></td><td>另通知人/进口商邮箱</td></tr><tr><td></td><td></td><td>vatnumber</td><td>String</td><td>50</td><td></td><td>VAT/税号</td></tr><tr><td></td><td></td><td>eorinumber</td><td>String</td><td>50</td><td></td><td>EORI/企业号</td></tr><tr><td></td><td></td><td>vatcorpname</td><td>String</td><td>100</td><td></td><td>VAT公司名称</td></tr><tr><td></td><td></td><td>vataddress</td><td>String</td><td>200</td><td></td><td>VAT公司地址</td></tr><tr><td></td><td></td><td>freight</td><td>Double</td><td></td><td></td><td>打单运费</td></tr><tr><td></td><td></td><td>extrafees</td><td>Double</td><td></td><td></td><td>打单杂费</td></tr><tr><td></td><td></td><td>currencycode</td><td>String</td><td>5</td><td></td><td>费用币别</td></tr><tr><td></td><td></td><td>residential</td><td>String</td><td>1</td><td></td><td>是否住宅地址（0：否，1：是）</td></tr><tr><td></td><td></td><td>ispaperless</td><td>Integer</td><td>1</td><td></td><td>是否无纸化（2：是）<span style="color:red;">需接口支持无纸化才生效</span></td></tr><tr><td></td><td></td><td>deliverysitecode</td><td>String</td><td></td><td></td><td>预计交货站点</td></tr><tr><td></td><td></td><td>deliverydate</td><td>String</td><td></td><td></td><td>预计交货时间</td></tr><tr><td></td><td></td><td>resdelivertime</td><td>String</td><td></td><td></td><td>亚马逊送达时段(如：2025-09-30)</td></tr><tr><td></td><td></td><td>interfacefieldvalue</td><td>String</td><td></td><td></td><td>其它扩展字段<br>"{\"fapiaohao\":\"发票号\",\"invoice_fee\":\"发票运费\",\"other_fee\":\"其他费用\"}"</td></tr><tr><td></td><td></td><td>platformbillid</td><td>String</td><td></td><td></td><td>尾程单号<br></td></tr><tr><td></td><td></td><td>labeldata</td><td>String</td><td></td><td></td><td>平台标签<br>使用完整的URL传值</td></tr><tr><td></td><td colspan="2">volumes</td><td>JSONArray</td><td></td><td></td><td>材积信息</td></tr><tr><td></td><td></td><td>number</td><td>String</td><td>20</td><td>Y</td><td style="color:red;">箱序号（如第一箱传 1 ，如第 2 到第 5 箱 长，宽，高 相同时 传 2-5，箱序号 不可重复）</td></tr><tr><td></td><td></td><td>customerchildnumber</td><td>String</td><td>50</td><td></td><td>客户子单号</td></tr><tr><td></td><td></td><td>prelength</td><td>Double</td><td></td><td>Y</td><td>长(CM)</td></tr><tr><td></td><td></td><td>prewidth</td><td>Double</td><td></td><td>Y</td><td>宽(CM)</td></tr><tr><td></td><td></td><td>preheight</td><td>Double</td><td></td><td>Y</td><td>高(CM)</td></tr><tr><td></td><td></td><td>prerweight</td><td>Double</td><td></td><td>Y</td><td>单件重量(KG)</td></tr><tr><td></td><td></td><td>palletnum</td><td>Integer</td><td></td><td></td><td>托盘件数</td></tr><tr><td></td><td colspan="2">items</td><td>JSONArray</td><td></td><td></td><td>物品信息</td></tr><tr><td></td><td></td><td>number</td><td>String</td><td>20</td><td>Y</td><td style="color:red;">箱序号（如第一箱传 1 ，如第 2 到第 10 箱 都装有该物品则传 2-10）</td></tr><tr><td></td><td></td><td>skucode</td><td>String</td><td>50</td><td></td><td>商品SKU</td></tr><tr><td></td><td></td><td>cnname</td><td>String</td><td>100</td><td>Y</td><td>物品中文名</td></tr><tr><td></td><td></td><td>enname</td><td>String</td><td>100</td><td>Y</td><td>物品英文名</td></tr><tr><td></td><td></td><td>weight</td><td>Double</td><td></td><td>Y</td><td>单箱物品净重(KG)</td></tr><tr><td></td><td></td><td>mweight</td><td>Double</td><td></td><td></td><td>单箱物品毛重(KG)</td></tr><tr><td></td><td></td><td>quantity</td><td>Integer</td><td></td><td>Y</td><td>单箱数量</td></tr><tr><td></td><td></td><td>quantityunit</td><td>String</td><td>10</td><td></td><td>数量单位</td></tr><tr><td></td><td></td><td>price</td><td>Double</td><td></td><td>Y</td><td>申报单价</td></tr><tr><td></td><td></td><td>declarecurrency</td><td>String</td><td>10</td><td>Y</td><td>申报币别</td></tr><tr><td></td><td></td><td>hscode</td><td>String</td><td>50</td><td></td><td>海关编码</td></tr><tr><td></td><td></td><td>destinationhscode</td><td>String</td><td>50</td><td></td><td>目的地海关编码</td></tr><tr><td></td><td></td><td>norms</td><td>String</td><td>50</td><td></td><td>规格</td></tr><tr><td></td><td></td><td>category</td><td>String</td><td>50</td><td></td><td>类别</td></tr><tr><td></td><td></td><td>note</td><td>String</td><td>200</td><td></td><td>配货信息</td></tr><tr><td></td><td></td><td>usage</td><td>String</td><td>100</td><td></td><td>用途(中文)</td></tr><tr><td></td><td></td><td>enusage</td><td>String</td><td>100</td><td></td><td>用途(英文)</td></tr><tr><td></td><td></td><td>material</td><td>String</td><td>100</td><td></td><td>材质（中文）</td></tr><tr><td></td><td></td><td>enmaterial</td><td>String</td><td>100</td><td></td><td>材质(英文)</td></tr><tr><td></td><td></td><td>salesllink</td><td>String</td><td>200</td><td></td><td>销售链接</td></tr><tr><td></td><td></td><td>origin</td><td>String</td><td>20</td><td></td><td>产地</td></tr><tr><td></td><td></td><td>brand</td><td>String</td><td>50</td><td></td><td>品牌</td></tr><tr><td></td><td></td><td>model</td><td>String</td><td>50</td><td></td><td>型号</td></tr><tr><td></td><td></td><td>boxnumber</td><td>String</td><td>50</td><td></td><td>物品箱号</td></tr><tr><td></td><td></td><td>fbanumber</td><td>String</td><td>50</td><td></td><td>物品FBA ID</td></tr><tr><td></td><td></td><td>poanumber</td><td>String</td><td>50</td><td></td><td>物品POAnimber</td></tr><tr><td></td><td></td><td>image</td><td>String</td><td></td><td></td><td>产品图片(Base64)</td></tr><tr><td></td><td></td><td>imgext</td><td>String</td><td></td><td></td><td>产品图片格式（.gif、.jpg、.png、.jpeg）</td></tr><tr><td></td><td></td><td>isbatterys</td><td>Integer</td><td></td><td>Y</td><td>是否带电(0：否，1：是)</td></tr><tr><td></td><td></td><td>ismagnets</td><td>Integer</td><td></td><td>Y</td><td>是否带磁(0：否，1：是)</td></tr><tr><td></td><td></td><td>isliquids</td><td>Integer</td><td></td><td>Y</td><td>是否液体(0：否，1：是)</td></tr><tr><td></td><td></td><td>ispowders</td><td>Integer</td><td></td><td>Y</td><td>是否粉末(0：否，1：是)</td></tr></tbody></table>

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
12. "number": "5",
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
31. "consigneeemail": "admin@Nwabisa.com",
32. "deliverysitecode": "0527"
33. },
34. "volumes": \[
35. {
36. "number": "1",
37. "customerchildnumber": "CH-85120-1001",
38. "prewidth": "50",
39. "prelength": "50",
40. "preheight": "50",
41. "prerweight": "15.55"
42. },
43. {
44. "number": "2-5",
45. "customerchildnumber": "CH-85120-1001",
46. "prewidth": "50",
47. "prelength": "50",
48. "preheight": "50",
49. "prerweight": "15.55"
50. }
51. \],
52. "items": \[
53. {
54. "number": "1-5",
55. "skucode": "PK-08-001",
56. "cnname": "手机壳",
57. "enname": "iphone case",
58. "hscode": "PK896732",
59. "quantity": "10",
60. "quantityunit": "PCS",
61. "price": "5.87",
62. "declarecurrency": "USD",
63. "weight": "1.15",
64. "origin": "CN",
65. "model": "P40",
66. "note": "华为 P40 手机壳",
67. "material": "http://xxx.xxx.xxx",
68. "brand": "华为",
69. "usage": ""
70. }
71. \]
72. }
73. \]
74. }

响应数据

### 响应字段说明

<table><thead><tr><th colspan="2">字段名称</th><th colspan="2">字段说明</th></tr></thead><tbody><tr><td colspan="2">code</td><td>接口请求是否通过 0：表示接口请求通过，其他表示失败</td></tr><tr><td colspan="2">msg</td><td colspan="2">说明信息</td></tr><tr><td colspan="3">data</td><td></td></tr><tr><td></td><td>code</td><td colspan="2">下单是否成功 0：表示接口请求通过，-1：表示失败</td></tr><tr><td></td><td>msg</td><td colspan="2">说明信息</td></tr><tr><td></td><td>customernumber</td><td colspan="2">客户参考号1</td></tr><tr><td></td><td>systemnumber</td><td colspan="2">我方系统单号</td></tr><tr><td></td><td>waybillnumber</td><td>运单号 ( 运单号为空时根据业务需求是否后续再调用 <span style="color:blue;">[ 获取单号 ] </span>接口获取单号 )</td></tr><tr><td></td><td>childs</td><td>子单号</td></tr><tr><td></td><td style="padding-left:30px;">systemnumber</td><td>系统子单号</td></tr><tr><td></td><td style="padding-left:30px;">customernumber</td><td>客户子单号</td></tr><tr><td></td><td style="padding-left:30px;">tracknumber</td><td>转单子单号</td></tr></tbody></table>

### 响应数据示例

### 响应报文

1. {
2. "code": 0,
3. "msg": "调用成功",
4. "data": \[
5. {
6. "code": 0,
7. "msg": "下单成功",
8. "customernumber": "T620200611-1001",
9. "systemnumber": "1591857709631",
10. "waybillnumber": "EV2145664012CN",
11. "childs": \[
12. {
13. "customernumber": "CH-85120-1001",
14. "systemnumber": "1591857709631-1",
15. "tracknumber": "1Z76V3R40448621361"
16. },
17. {
18. "customernumber": "CH-85120-1002",
19. "systemnumber": "1591857709631-2",
20. "tracknumber": "1Z76V3R40448621362"
21. },
22. {
23. "customernumber": "CH-85120-1003",
24. "systemnumber": "1591857709631-3",
25. "tracknumber": "1Z76V3R40448621363"
26. },
27. {
28. "customernumber": "CH-85120-1004",
29. "systemnumber": "1591857709631-4",
30. "tracknumber": "1Z76V3R40448621363"
31. },
32. {
33. "customernumber": "CH-85120-1005",
34. "systemnumber": "1591857709631-5",
35. "tracknumber": "1Z76V3R40448621363"
36. }
37. \]
38. }
39. \]
40. }