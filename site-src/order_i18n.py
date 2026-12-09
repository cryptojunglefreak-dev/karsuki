# -*- coding: utf-8 -*-
"""Order form: settings, options and translations (6 languages).
Edit WEB3FORMS_KEY / TRANSFER_DISCOUNT here, then run build.py."""

# Free form-to-email service for the static site: https://web3forms.com
# Enter info@karsuki.com there, paste the access key you receive by email.
# Empty = the form opens the customer's email app with the order filled in.
WEB3FORMS_KEY = "1f6e8c22-b75b-4228-8a5d-82533a648eb6"
ORDER_EMAIL = "info@karsuki.com"

# Discount for bank transfer, in percent (0 = hide it everywhere)
TRANSFER_DISCOUNT = 3

# Orderable options per product: (key, price EUR after sale, label per language)
OPTIONS = {
  "wrc":     [("kit", 8415, {})],
  "kit22b":  [("kit", 7565, {})],
  "bumpers": [("front", 850, {"en":"Front bumper","ja":"フロントバンパー","zh":"前保险杠","vi":"Cản trước","th":"กันชนหน้า","ko":"프런트 범퍼"}),
              ("rear", 765, {"en":"Rear bumper","ja":"リアバンパー","zh":"后保险杠","vi":"Cản sau","th":"กันชนหลัง","ko":"리어 범퍼"}),
              ("both", 1615, {"en":"Front + rear bumper","ja":"フロント＋リアバンパー","zh":"前+后保险杠","vi":"Cản trước + sau","th":"กันชนหน้า + หลัง","ko":"프런트 + 리어 범퍼"})],
  "wing":    [("wing", 1445, {})],
  "fullset": [("set", 9775, {})],
}

T = {
"en": {
 "orderNow":"Order now","orderTitle":"Order","transferWord":"by bank transfer",
 "orderLead":"Send your order and we will email you a pro forma invoice with the exact shipping cost to your address. Production (1–4 weeks) starts after payment.",
 "payNote":"Pay by bank transfer (−3%), card, Apple Pay, Google Pay or PayPal. Invoices for private customers and companies.",
 "fProduct":"Product","fVariant":"Option","fQty":"Quantity","fBuyer":"Buying as","fPrivate":"Private person","fCompany":"Company",
 "fCompanyName":"Company name","fVat":"VAT / Tax ID","fName":"Full name","fEmail":"Email","fPhone":"Phone (for the carrier)",
 "fStreet":"Street and number","fZip":"Postal code","fCity":"City","fCountry":"Country","fPay":"Preferred payment",
 "payTransfer":"Bank transfer (IBAN)","payCard":"Card, Apple Pay, Google Pay","payPaypal":"PayPal","fNotes":"Notes (optional)",
 "fConsent":"I understand this is an order request: KARSUKI confirms it with a pro forma invoice and production starts after payment.",
 "fSubmit":"Send order","fSending":"Sending…",
 "fOk":"Thank you! Your order has been sent. We will reply by email with your pro forma invoice.",
 "fMail":"Your email app has opened with the order filled in. Please press Send there.",
 "fErr":"Something went wrong. Please email us at info@karsuki.com."},
"ja": {
 "orderNow":"今すぐ注文","orderTitle":"ご注文","transferWord":"銀行振込の場合",
 "orderLead":"ご注文を送信いただくと、お届け先までの正確な送料を含むプロフォーマ請求書をメールでお送りします。製作（1〜4週間）はご入金後に開始します。",
 "payNote":"銀行振込（3%割引）、カード、Apple Pay、Google Pay、PayPalでお支払いいただけます。個人・法人どちらにも請求書を発行します。",
 "fProduct":"製品","fVariant":"オプション","fQty":"数量","fBuyer":"ご購入区分","fPrivate":"個人","fCompany":"法人",
 "fCompanyName":"会社名","fVat":"VAT／税番号","fName":"氏名","fEmail":"メール","fPhone":"電話番号（配送業者用）",
 "fStreet":"番地・建物名","fZip":"郵便番号","fCity":"市区町村","fCountry":"国","fPay":"ご希望のお支払い方法",
 "payTransfer":"銀行振込（IBAN）","payCard":"カード、Apple Pay、Google Pay","payPaypal":"PayPal","fNotes":"備考（任意）",
 "fConsent":"これは注文リクエストであり、KARSUKIがプロフォーマ請求書で確定し、入金後に製作を開始することを了承します。",
 "fSubmit":"注文を送信","fSending":"送信中…",
 "fOk":"ありがとうございます！ご注文を受け付けました。プロフォーマ請求書をメールでお送りします。",
 "fMail":"注文内容が入力されたメールアプリが開きました。送信ボタンを押してください。",
 "fErr":"送信できませんでした。info@karsuki.com までメールでご連絡ください。"},
"zh": {
 "orderNow":"立即订购","orderTitle":"订购","transferWord":"银行转账价",
 "orderLead":"提交订单后，我们将通过邮件发送形式发票，其中包含到您地址的准确运费。付款后开始生产（1–4周）。",
 "payNote":"支持银行转账（优惠3%）、银行卡、Apple Pay、Google Pay 或 PayPal。可为个人和企业开具发票。",
 "fProduct":"产品","fVariant":"选项","fQty":"数量","fBuyer":"购买身份","fPrivate":"个人","fCompany":"公司",
 "fCompanyName":"公司名称","fVat":"增值税号／税号","fName":"姓名","fEmail":"邮箱","fPhone":"电话（供承运商联系）",
 "fStreet":"街道和门牌号","fZip":"邮政编码","fCity":"城市","fCountry":"国家","fPay":"首选付款方式",
 "payTransfer":"银行转账（IBAN）","payCard":"银行卡、Apple Pay、Google Pay","payPaypal":"PayPal","fNotes":"备注（可选）",
 "fConsent":"我了解这是订购请求：KARSUKI 将以形式发票确认订单，付款后开始生产。",
 "fSubmit":"提交订单","fSending":"发送中…",
 "fOk":"谢谢！您的订单已发送，我们将通过邮件发送形式发票。",
 "fMail":"已打开您的邮件应用并填好订单内容，请在其中点击发送。",
 "fErr":"发送失败，请发邮件至 info@karsuki.com。"},
"vi": {
 "orderNow":"Đặt hàng ngay","orderTitle":"Đặt hàng","transferWord":"khi chuyển khoản",
 "orderLead":"Gửi đơn hàng và chúng tôi sẽ email cho bạn hóa đơn proforma kèm phí vận chuyển chính xác đến địa chỉ của bạn. Sản xuất (1–4 tuần) bắt đầu sau khi thanh toán.",
 "payNote":"Thanh toán bằng chuyển khoản (giảm 3%), thẻ, Apple Pay, Google Pay hoặc PayPal. Xuất hóa đơn cho cá nhân và doanh nghiệp.",
 "fProduct":"Sản phẩm","fVariant":"Tùy chọn","fQty":"Số lượng","fBuyer":"Mua với tư cách","fPrivate":"Cá nhân","fCompany":"Doanh nghiệp",
 "fCompanyName":"Tên công ty","fVat":"Mã số thuế / VAT","fName":"Họ và tên","fEmail":"Email","fPhone":"Số điện thoại (cho đơn vị vận chuyển)",
 "fStreet":"Số nhà, tên đường","fZip":"Mã bưu chính","fCity":"Thành phố","fCountry":"Quốc gia","fPay":"Phương thức thanh toán mong muốn",
 "payTransfer":"Chuyển khoản (IBAN)","payCard":"Thẻ, Apple Pay, Google Pay","payPaypal":"PayPal","fNotes":"Ghi chú (không bắt buộc)",
 "fConsent":"Tôi hiểu đây là yêu cầu đặt hàng: KARSUKI xác nhận bằng hóa đơn proforma và bắt đầu sản xuất sau khi thanh toán.",
 "fSubmit":"Gửi đơn hàng","fSending":"Đang gửi…",
 "fOk":"Cảm ơn bạn! Đơn hàng đã được gửi. Chúng tôi sẽ gửi hóa đơn proforma qua email.",
 "fMail":"Ứng dụng email đã mở với nội dung đơn hàng. Vui lòng bấm Gửi.",
 "fErr":"Đã xảy ra lỗi. Vui lòng gửi email tới info@karsuki.com."},
"th": {
 "orderNow":"สั่งซื้อเลย","orderTitle":"สั่งซื้อ","transferWord":"เมื่อโอนเงิน",
 "orderLead":"ส่งคำสั่งซื้อแล้วเราจะส่งใบแจ้งหนี้ล่วงหน้า (proforma) ทางอีเมล พร้อมค่าจัดส่งจริงถึงที่อยู่ของคุณ การผลิต (1–4 สัปดาห์) เริ่มหลังชำระเงิน",
 "payNote":"ชำระด้วยการโอนเงิน (ลด 3%), บัตร, Apple Pay, Google Pay หรือ PayPal ออกใบแจ้งหนี้ให้ทั้งบุคคลและบริษัท",
 "fProduct":"สินค้า","fVariant":"ตัวเลือก","fQty":"จำนวน","fBuyer":"ซื้อในนาม","fPrivate":"บุคคลทั่วไป","fCompany":"บริษัท",
 "fCompanyName":"ชื่อบริษัท","fVat":"เลขประจำตัวผู้เสียภาษี / VAT","fName":"ชื่อ-นามสกุล","fEmail":"อีเมล","fPhone":"โทรศัพท์ (สำหรับผู้ขนส่ง)",
 "fStreet":"บ้านเลขที่และถนน","fZip":"รหัสไปรษณีย์","fCity":"เมือง","fCountry":"ประเทศ","fPay":"วิธีชำระเงินที่ต้องการ",
 "payTransfer":"โอนเงินผ่านธนาคาร (IBAN)","payCard":"บัตร, Apple Pay, Google Pay","payPaypal":"PayPal","fNotes":"หมายเหตุ (ไม่บังคับ)",
 "fConsent":"ฉันเข้าใจว่านี่คือคำขอสั่งซื้อ KARSUKI จะยืนยันด้วยใบแจ้งหนี้ล่วงหน้า และเริ่มผลิตหลังได้รับชำระเงิน",
 "fSubmit":"ส่งคำสั่งซื้อ","fSending":"กำลังส่ง…",
 "fOk":"ขอบคุณ! ส่งคำสั่งซื้อเรียบร้อยแล้ว เราจะส่งใบแจ้งหนี้ล่วงหน้าทางอีเมล",
 "fMail":"แอปอีเมลของคุณเปิดขึ้นพร้อมรายละเอียดคำสั่งซื้อแล้ว กรุณากดส่ง",
 "fErr":"เกิดข้อผิดพลาด กรุณาอีเมลถึง info@karsuki.com"},
"ko": {
 "orderNow":"지금 주문하기","orderTitle":"주문","transferWord":"은행 송금 시",
 "orderLead":"주문을 보내주시면 배송지까지의 정확한 배송비가 포함된 프로포마 인보이스를 이메일로 보내드립니다. 제작(1–4주)은 결제 후 시작됩니다.",
 "payNote":"은행 송금(3% 할인), 카드, Apple Pay, Google Pay 또는 PayPal로 결제할 수 있습니다. 개인과 법인 모두 인보이스를 발행합니다.",
 "fProduct":"제품","fVariant":"옵션","fQty":"수량","fBuyer":"구매 유형","fPrivate":"개인","fCompany":"법인",
 "fCompanyName":"회사명","fVat":"VAT / 사업자 번호","fName":"성명","fEmail":"이메일","fPhone":"전화번호 (운송사 연락용)",
 "fStreet":"도로명 및 번지","fZip":"우편번호","fCity":"도시","fCountry":"국가","fPay":"희망 결제 방법",
 "payTransfer":"은행 송금 (IBAN)","payCard":"카드, Apple Pay, Google Pay","payPaypal":"PayPal","fNotes":"메모 (선택)",
 "fConsent":"이것은 주문 요청이며, KARSUKI가 프로포마 인보이스로 확정하고 결제 후 제작을 시작한다는 것을 이해합니다.",
 "fSubmit":"주문 보내기","fSending":"전송 중…",
 "fOk":"감사합니다! 주문이 전송되었습니다. 프로포마 인보이스를 이메일로 보내드리겠습니다.",
 "fMail":"주문 내용이 입력된 이메일 앱이 열렸습니다. 보내기를 눌러주세요.",
 "fErr":"오류가 발생했습니다. info@karsuki.com 으로 이메일을 보내주세요."},
}
