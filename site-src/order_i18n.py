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
  "wrc":     [("kit", 8910, {"en":"Complete kit (front + rear)","ja":"フルキット（フロント＋リア）","zh":"全套（前+后）","vi":"Trọn bộ (trước + sau)","th":"ชุดเต็ม (หน้า + หลัง)","ko":"풀 키트 (프런트 + 리어)"}),
              ("front", 3564, {"en":"Only front fenders","ja":"フロントフェンダーのみ","zh":"仅前翼子板","vi":"Chỉ vè trước","th":"เฉพาะแก้มหน้า","ko":"프런트 펜더만"}),
              ("rear", 5346, {"en":"Only rear quarters","ja":"リアクォーターのみ","zh":"仅后翼子板","vi":"Chỉ hông sau","th":"เฉพาะบังโคลนหลัง","ko":"리어 쿼터만"})],
  "kit22b":  [("kit", 8010, {"en":"Complete kit (front + rear)","ja":"フルキット（フロント＋リア）","zh":"全套（前+后）","vi":"Trọn bộ (trước + sau)","th":"ชุดเต็ม (หน้า + หลัง)","ko":"풀 키트 (프런트 + 리어)"}),
              ("front", 3204, {"en":"Only front fenders","ja":"フロントフェンダーのみ","zh":"仅前翼子板","vi":"Chỉ vè trước","th":"เฉพาะแก้มหน้า","ko":"프런트 펜더만"}),
              ("rear", 4806, {"en":"Only rear quarters","ja":"リアクォーターのみ","zh":"仅后翼子板","vi":"Chỉ hông sau","th":"เฉพาะบังโคลนหลัง","ko":"리어 쿼터만"})],
  "bumpers": [("front", 900, {"en":"Front bumper","ja":"フロントバンパー","zh":"前保险杠","vi":"Cản trước","th":"กันชนหน้า","ko":"프런트 범퍼"}),
              ("rear", 810, {"en":"Rear bumper","ja":"リアバンパー","zh":"后保险杠","vi":"Cản sau","th":"กันชนหลัง","ko":"리어 범퍼"}),
              ("both", 1710, {"en":"Front + rear bumper","ja":"フロント＋リアバンパー","zh":"前+后保险杠","vi":"Cản trước + sau","th":"กันชนหน้า + หลัง","ko":"프런트 + 리어 범퍼"})],
  "wing":    [("wing", 1530, {})],
  "fullset": [("set", 10350, {})],
  "skirts":  [("set", 800, {})],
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

# =======================================================================
# BUY NOW (card / Apple Pay / Google Pay) via Stripe Checkout + Cloudflare Worker
# =======================================================================
# Address of the Cloudflare Worker, e.g. "https://karsuki-checkout.<you>.workers.dev"
# Empty = no "Buy now" button (the bank-transfer form keeps working).
PAY_ENDPOINT = ""

# Company details for the footer and legal pages (Terms, Returns, Privacy).
# The legal links appear in the footer once "name" is filled in.
COMPANY = {
    "name": "KARSUKI – Łukasz Dzierżyk",
    "address": "Mszczonowska 35, 05-555 Tarczyn, Poland",
    "nip": "",           # Polish tax ID (NIP)
    "vat_eu": "",        # EU VAT number, e.g. PL1234567890
    "email": "info@karsuki.com",
    "phone": "+48 535 709 000",
}

# Packed crate weight per option, kg (shipping tier = total order weight)
WEIGHTS = {"wrc:kit": 75, "wrc:front": 32, "wrc:rear": 48, "kit22b:kit": 70, "kit22b:front": 30, "kit22b:rear": 45, "bumpers:front": 15, "bumpers:rear": 14,
           "bumpers:both": 29, "wing:wing": 12, "fullset:set": 130,
           "skirts:set": 30}
# Large (bulky) parts: big crates even when light. Their shipping gets a surcharge:
# +SURCHARGE_PCT % of what the bulky parts alone would cost to ship (rounded to 5 EUR).
# One bumper / side skirts alone = regular rate +30 %. Other parts unchanged.
BULKY = ["bumpers:front", "bumpers:rear", "bumpers:both", "skirts:set"]
SURCHARGE_PCT = 30
TIERS = [20, 50, 100, 200]          # upper limits in kg; heavier -> use the form
ZONES = {
  "PL":   ["PL"],
  "EU1":  ["DE","CZ","SK","AT","LT","LV","EE","HU","DK","NL","BE","LU"],
  "EU2":  ["FR","IT","ES","PT","IE","SE","FI","GR","RO","BG","HR","SI","CY","MT"],
  "EUX":  ["GB","CH","NO","IS","LI"],
  "ASIA": ["JP","KR","CN","HK","TW","SG","TH","MY","VN","PH","ID","MO","BN"],
  "ME":   ["AE","SA","QA","KW","BH","OM","IL"],
  "NA":   ["US","CA"],
  "OC":   ["AU","NZ"],
  "ROW":  ["IN","TR","ZA","BR","MX","CL"],
}
RATES = {   # EUR per tier (<=20, <=50, <=100, <=200 kg) - raised +25% on 10.12.2026
  "PL": [50, 75, 125, 190],     "EU1": [115, 175, 290, 415],  "EU2": [165, 240, 375, 550],
  "EUX": [225, 325, 525, 750],  "ASIA": [500, 815, 1250, 1815], "ME": [475, 750, 1190, 1690],
  "NA": [565, 940, 1375, 2000], "OC": [625, 1000, 1565, 2250], "ROW": [690, 1125, 1750, 2500],
}

PAY_T = {
"en": {"buyNow":"Buy now","payTransferBtn":"Bank transfer −3%","buyTitle":"Secure checkout","fCountryShip":"Delivery country",
  "selectCountry":"Select country","sumShipping":"Crated shipping from Poland","sumTotal":"Total","payBtn":"Pay securely",
  "loading":"Calculating…","securePay":"Secure payment by Stripe",
  "redirectNote":"You will continue on Stripe's secure payment page. Your card details never reach KARSUKI.",
  "termsNote":"By paying you accept our Terms and Returns policy.","terms":"Terms","returns":"Returns","privacy":"Privacy",
  "tooHeavy":"This order is too large for online checkout. Please use the bank transfer form and we will quote the freight.",
  "quoteErr":"Shipping could not be calculated. Please try again or use the bank transfer form.",
  "close":"Close",
  "tyTitle":"Thank you for your order","tyText":"Your payment has been received. Your invoice will arrive by email shortly. Production takes 1–4 weeks, and we will email you the tracking number when your crate ships.","tyHome":"Back to KARSUKI"},
"ja": {"buyNow":"今すぐ購入","payTransferBtn":"銀行振込で3%割引","buyTitle":"安全なお支払い","fCountryShip":"お届け先の国",
  "selectCountry":"国を選択","sumShipping":"ポーランドからの木箱配送","sumTotal":"合計","payBtn":"安全に支払う",
  "loading":"計算中…","securePay":"Stripeによる安全な決済",
  "redirectNote":"Stripeの安全な決済ページに移動します。カード情報がKARSUKIに渡ることはありません。",
  "termsNote":"お支払いにより、利用規約と返品ポリシーに同意したものとみなされます。","terms":"利用規約","returns":"返品","privacy":"プライバシー",
  "tooHeavy":"このご注文はオンライン決済には大きすぎます。銀行振込フォームをご利用ください。送料をお見積もりします。",
  "quoteErr":"送料を計算できませんでした。もう一度お試しいただくか、銀行振込フォームをご利用ください。",
  "close":"閉じる",
  "tyTitle":"ご注文ありがとうございます","tyText":"お支払いを確認しました。請求書はまもなくメールで届きます。製作には1〜4週間かかり、発送時に追跡番号をメールでお知らせします。","tyHome":"KARSUKIに戻る"},
"zh": {"buyNow":"立即购买","payTransferBtn":"银行转账优惠3%","buyTitle":"安全结账","fCountryShip":"收货国家",
  "selectCountry":"选择国家","sumShipping":"从波兰装箱运输","sumTotal":"合计","payBtn":"安全付款",
  "loading":"计算中…","securePay":"由 Stripe 提供安全支付",
  "redirectNote":"您将进入 Stripe 安全支付页面，您的卡信息不会经过 KARSUKI。",
  "termsNote":"付款即表示您接受我们的条款和退货政策。","terms":"条款","returns":"退货","privacy":"隐私",
  "tooHeavy":"此订单超出在线结账范围，请使用银行转账表单，我们将为您报运费。",
  "quoteErr":"无法计算运费，请重试或使用银行转账表单。",
  "close":"关闭",
  "tyTitle":"感谢您的订购","tyText":"我们已收到您的付款，发票将很快通过邮件发送。生产需要1–4周，发货时我们会通过邮件发送追踪号码。","tyHome":"返回 KARSUKI"},
"vi": {"buyNow":"Mua ngay","payTransferBtn":"Chuyển khoản −3%","buyTitle":"Thanh toán an toàn","fCountryShip":"Quốc gia nhận hàng",
  "selectCountry":"Chọn quốc gia","sumShipping":"Vận chuyển đóng thùng từ Ba Lan","sumTotal":"Tổng cộng","payBtn":"Thanh toán an toàn",
  "loading":"Đang tính…","securePay":"Thanh toán bảo mật bởi Stripe",
  "redirectNote":"Bạn sẽ tiếp tục trên trang thanh toán bảo mật của Stripe. Thông tin thẻ không bao giờ đến KARSUKI.",
  "termsNote":"Khi thanh toán, bạn đồng ý với Điều khoản và Chính sách đổi trả của chúng tôi.","terms":"Điều khoản","returns":"Đổi trả","privacy":"Quyền riêng tư",
  "tooHeavy":"Đơn hàng này quá lớn để thanh toán trực tuyến. Vui lòng dùng biểu mẫu chuyển khoản, chúng tôi sẽ báo giá vận chuyển.",
  "quoteErr":"Không tính được phí vận chuyển. Vui lòng thử lại hoặc dùng biểu mẫu chuyển khoản.",
  "close":"Đóng",
  "tyTitle":"Cảm ơn bạn đã đặt hàng","tyText":"Chúng tôi đã nhận được thanh toán. Hóa đơn sẽ được gửi qua email trong giây lát. Sản xuất mất 1–4 tuần, chúng tôi sẽ email mã vận đơn khi hàng được gửi đi.","tyHome":"Quay lại KARSUKI"},
"th": {"buyNow":"ซื้อเลย","payTransferBtn":"โอนเงิน ลด 3%","buyTitle":"ชำระเงินอย่างปลอดภัย","fCountryShip":"ประเทศปลายทาง",
  "selectCountry":"เลือกประเทศ","sumShipping":"ค่าขนส่งบรรจุลังจากโปแลนด์","sumTotal":"ยอดรวม","payBtn":"ชำระเงินอย่างปลอดภัย",
  "loading":"กำลังคำนวณ…","securePay":"ชำระเงินปลอดภัยผ่าน Stripe",
  "redirectNote":"คุณจะไปต่อที่หน้าชำระเงินที่ปลอดภัยของ Stripe ข้อมูลบัตรของคุณจะไม่ถูกส่งถึง KARSUKI",
  "termsNote":"การชำระเงินถือว่าคุณยอมรับข้อกำหนดและนโยบายการคืนสินค้าของเรา","terms":"ข้อกำหนด","returns":"การคืนสินค้า","privacy":"ความเป็นส่วนตัว",
  "tooHeavy":"คำสั่งซื้อนี้ใหญ่เกินกว่าจะชำระออนไลน์ได้ กรุณาใช้แบบฟอร์มโอนเงิน แล้วเราจะเสนอราคาค่าขนส่ง",
  "quoteErr":"ไม่สามารถคำนวณค่าขนส่งได้ กรุณาลองอีกครั้งหรือใช้แบบฟอร์มโอนเงิน",
  "close":"ปิด",
  "tyTitle":"ขอบคุณสำหรับคำสั่งซื้อ","tyText":"เราได้รับการชำระเงินแล้ว ใบแจ้งหนี้จะส่งถึงอีเมลของคุณในไม่ช้า การผลิตใช้เวลา 1–4 สัปดาห์ และเราจะส่งเลขพัสดุทางอีเมลเมื่อจัดส่ง","tyHome":"กลับสู่ KARSUKI"},
"ko": {"buyNow":"바로 구매","payTransferBtn":"은행 송금 3% 할인","buyTitle":"안전한 결제","fCountryShip":"배송 국가",
  "selectCountry":"국가 선택","sumShipping":"폴란드발 크레이트 배송","sumTotal":"합계","payBtn":"안전하게 결제",
  "loading":"계산 중…","securePay":"Stripe 안전 결제",
  "redirectNote":"Stripe의 안전한 결제 페이지에서 계속됩니다. 카드 정보는 KARSUKI에 전달되지 않습니다.",
  "termsNote":"결제 시 이용약관 및 반품 정책에 동의하는 것으로 간주됩니다.","terms":"이용약관","returns":"반품","privacy":"개인정보",
  "tooHeavy":"이 주문은 온라인 결제에 비해 너무 큽니다. 은행 송금 양식을 이용해 주시면 운송비를 견적해 드립니다.",
  "quoteErr":"배송비를 계산할 수 없습니다. 다시 시도하거나 은행 송금 양식을 이용해 주세요.",
  "close":"닫기",
  "tyTitle":"주문해 주셔서 감사합니다","tyText":"결제가 확인되었습니다. 인보이스가 곧 이메일로 발송됩니다. 제작에는 1–4주가 소요되며, 발송 시 운송장 번호를 이메일로 보내드립니다.","tyHome":"KARSUKI로 돌아가기"},
}
for _l, _d in PAY_T.items():
    T[_l].update(_d)


NEWS_T = {
"en": {"newBadge":"New","payNewTitle":"Pay online by card, Apple Pay & Google Pay","payNewText":"Secure Stripe checkout right from the product page. Prefer a bank transfer? You still save 3%.","soonBadge":"Coming soon","shopTitle":"KARSUKI gadget shop is loading","shopText":"Air fresheners, stickers, posters and apparel in our designs."},
"ja": {"newBadge":"新着","payNewTitle":"カード・Apple Pay・Google Payでオンライン決済","payNewText":"製品ページから安全なStripe決済。銀行振込なら引き続き3%割引。","soonBadge":"近日公開","shopTitle":"KARSUKIグッズショップ準備中","shopText":"当社デザインのエアフレッシュナー、ステッカー、ポスター、アパレル。"},
"zh": {"newBadge":"新功能","payNewTitle":"支持银行卡、Apple Pay 和 Google Pay 在线支付","payNewText":"在产品页面直接通过 Stripe 安全结账。选择银行转账仍可享受3%优惠。","soonBadge":"即将上线","shopTitle":"KARSUKI 周边商店即将开业","shopText":"采用我们设计的车用香氛、贴纸、海报和服饰。"},
"vi": {"newBadge":"Mới","payNewTitle":"Thanh toán trực tuyến bằng thẻ, Apple Pay và Google Pay","payNewText":"Thanh toán an toàn qua Stripe ngay trên trang sản phẩm. Chuyển khoản vẫn được giảm 3%.","soonBadge":"Sắp ra mắt","shopTitle":"Cửa hàng phụ kiện KARSUKI đang chuẩn bị","shopText":"Sáp thơm ô tô, sticker, poster và quần áo với thiết kế của chúng tôi."},
"th": {"newBadge":"ใหม่","payNewTitle":"ชำระเงินออนไลน์ด้วยบัตร, Apple Pay และ Google Pay","payNewText":"ชำระเงินอย่างปลอดภัยผ่าน Stripe ได้จากหน้าสินค้า โอนเงินผ่านธนาคารยังได้ส่วนลด 3%","soonBadge":"เร็ว ๆ นี้","shopTitle":"ร้านของที่ระลึก KARSUKI กำลังจะเปิด","shopText":"น้ำหอมติดรถ สติกเกอร์ โปสเตอร์ และเสื้อผ้าลายของเรา"},
"ko": {"newBadge":"신규","payNewTitle":"카드, Apple Pay, Google Pay 온라인 결제","payNewText":"제품 페이지에서 바로 Stripe로 안전하게 결제하세요. 은행 송금 시 여전히 3% 할인.","soonBadge":"출시 예정","shopTitle":"KARSUKI 굿즈 숍 준비 중","shopText":"KARSUKI 디자인의 차량용 방향제, 스티커, 포스터, 의류."},
}
for _l, _d in NEWS_T.items():
    T[_l].update(_d)
