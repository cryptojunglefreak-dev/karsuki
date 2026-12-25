# -*- coding: utf-8 -*-
"""Cart (koszyk) texts in 6 languages + the Cloudflare Worker address.

CART_WORKER_URL: paste the address of the Cloudflare Worker here
(e.g. "https://karsuki-cart.yourname.workers.dev"), then run build.py.
Empty = the cart is hidden and the site works as before (Buy now links + order form)."""

SHOP_URL = "https://shop.karsuki.com"   # merch / gadget shop (Shopify)
# All links to the gadget shop: header button, phone menu, homepage card, footer.
# False = no links yet, everything shows "coming soon".
# When the shop is ready: change to True and run build.py.
GADGET_SHOP_READY = False
CART_WORKER_URL = "https://karsuki-cart.cool-silence-cd66.workers.dev"

T = {
"en": { "shopOpenBadge": 'Shop open', "shopOpenTitle": 'KARSUKI gadget shop is open', "shopOpenText": 'Rally-inspired air fresheners from our 1st Edition series. Collect all 5 and save 15%.', "shopCta": 'Visit the shop',
      "addToCart": "Add to cart", "addedToCart": "Added to cart", "cartTitle": "Your cart",
       "cartEmpty": "Your cart is empty.", "cartRemove": "Remove", "sumProducts": "Products",
       "cartPay": "Pay by card", "cartContinue": "Continue shopping",
       "cartTooHeavy": "This order is too large for an instant shipping quote. Contact us and we will send you an offer.",
       "cartErr": "Payment could not be started. Please try again or contact us.",
       "cartShipNote": "Shipping is calculated from the total weight of your order.",
       "cartChoose": "Choose the delivery country to see shipping.",
       "cartTransfer": "Prefer bank transfer (−3%)? Contact us with your cart and we will send a pro forma invoice."},
"ja": { "shopOpenBadge": 'オープン', "shopOpenTitle": 'KARSUKIグッズショップ オープン', "shopOpenText": 'ラリーにインスパイアされた1st Editionシリーズのエアフレッシュナー。5種類まとめて購入で15%オフ。', "shopCta": 'ショップへ',
      "addToCart": "カートに追加", "addedToCart": "カートに追加しました", "cartTitle": "カート",
       "cartEmpty": "カートは空です。", "cartRemove": "削除", "sumProducts": "商品",
       "cartPay": "カードで支払う", "cartContinue": "買い物を続ける",
       "cartTooHeavy": "このご注文は即時送料見積もりの対象外です。お問い合わせいただければお見積もりをお送りします。",
       "cartErr": "決済を開始できませんでした。もう一度お試しいただくか、お問い合わせください。",
       "cartShipNote": "送料はご注文の総重量から計算されます。",
       "cartChoose": "送料を表示するには配送先の国を選択してください。",
       "cartTransfer": "銀行振込（−3%）をご希望ですか？カート内容をお知らせいただければ、プロフォーマ請求書をお送りします。"},
"zh": { "shopOpenBadge": '已开业', "shopOpenTitle": 'KARSUKI 周边商店现已开业', "shopOpenText": '灵感来自拉力赛车的 1st Edition 系列车用香氛。集齐 5 款立减 15%。', "shopCta": '进入商店',
      "addToCart": "加入购物车", "addedToCart": "已加入购物车", "cartTitle": "购物车",
       "cartEmpty": "购物车是空的。", "cartRemove": "移除", "sumProducts": "商品",
       "cartPay": "刷卡支付", "cartContinue": "继续购物",
       "cartTooHeavy": "此订单过大，无法即时报价运费。请联系我们，我们会为您发送报价。",
       "cartErr": "无法发起支付。请重试或联系我们。",
       "cartShipNote": "运费根据订单总重量计算。",
       "cartChoose": "请选择收货国家以查看运费。",
       "cartTransfer": "希望银行转账（−3%）？请把购物车内容发给我们，我们会寄送形式发票。"},
"vi": { "shopOpenBadge": 'Đã mở', "shopOpenTitle": 'Cửa hàng phụ kiện KARSUKI đã mở', "shopOpenText": 'Sáp thơm ô tô 1st Edition lấy cảm hứng từ xe rally. Mua đủ 5 mẫu, giảm 15%.', "shopCta": 'Vào cửa hàng',
      "addToCart": "Thêm vào giỏ", "addedToCart": "Đã thêm vào giỏ", "cartTitle": "Giỏ hàng",
       "cartEmpty": "Giỏ hàng trống.", "cartRemove": "Xóa", "sumProducts": "Sản phẩm",
       "cartPay": "Thanh toán bằng thẻ", "cartContinue": "Tiếp tục mua sắm",
       "cartTooHeavy": "Đơn hàng này quá lớn để báo phí vận chuyển ngay. Hãy liên hệ, chúng tôi sẽ gửi báo giá.",
       "cartErr": "Không thể bắt đầu thanh toán. Vui lòng thử lại hoặc liên hệ với chúng tôi.",
       "cartShipNote": "Phí vận chuyển được tính theo tổng trọng lượng đơn hàng.",
       "cartChoose": "Chọn quốc gia nhận hàng để xem phí vận chuyển.",
       "cartTransfer": "Muốn chuyển khoản (−3%)? Gửi giỏ hàng cho chúng tôi, chúng tôi sẽ gửi hóa đơn proforma."},
"th": { "shopOpenBadge": 'เปิดแล้ว', "shopOpenTitle": 'ร้านของที่ระลึก KARSUKI เปิดแล้ว', "shopOpenText": 'น้ำหอมติดรถซีรีส์ 1st Edition แรงบันดาลใจจากรถแรลลี่ สะสมครบ 5 แบบ ลด 15%', "shopCta": 'ไปที่ร้าน',
      "addToCart": "ใส่ตะกร้า", "addedToCart": "เพิ่มลงตะกร้าแล้ว", "cartTitle": "ตะกร้าสินค้า",
       "cartEmpty": "ตะกร้าว่างเปล่า", "cartRemove": "ลบ", "sumProducts": "สินค้า",
       "cartPay": "ชำระด้วยบัตร", "cartContinue": "เลือกซื้อต่อ",
       "cartTooHeavy": "คำสั่งซื้อนี้ใหญ่เกินกว่าจะคำนวณค่าส่งทันที ติดต่อเราแล้วเราจะส่งใบเสนอราคาให้",
       "cartErr": "ไม่สามารถเริ่มการชำระเงินได้ โปรดลองอีกครั้งหรือติดต่อเรา",
       "cartShipNote": "ค่าจัดส่งคำนวณจากน้ำหนักรวมของคำสั่งซื้อ",
       "cartChoose": "เลือกประเทศปลายทางเพื่อดูค่าจัดส่ง",
       "cartTransfer": "ต้องการโอนเงินผ่านธนาคาร (−3%)? ส่งรายการในตะกร้ามาให้เรา แล้วเราจะส่งใบแจ้งหนี้ล่วงหน้าให้"},
"ko": { "shopOpenBadge": '오픈', "shopOpenTitle": 'KARSUKI 굿즈 숍 오픈', "shopOpenText": '랠리카에서 영감을 받은 1st Edition 시리즈 차량용 방향제. 5종 모두 구매 시 15% 할인.', "shopCta": '숍 바로가기',
      "addToCart": "장바구니 담기", "addedToCart": "장바구니에 담았습니다", "cartTitle": "장바구니",
       "cartEmpty": "장바구니가 비어 있습니다.", "cartRemove": "삭제", "sumProducts": "상품",
       "cartPay": "카드로 결제", "cartContinue": "쇼핑 계속하기",
       "cartTooHeavy": "이 주문은 즉시 배송비 견적이 어렵습니다. 문의해 주시면 견적을 보내드립니다.",
       "cartErr": "결제를 시작할 수 없습니다. 다시 시도하시거나 문의해 주세요.",
       "cartShipNote": "배송비는 주문 총중량으로 계산됩니다.",
       "cartChoose": "배송비를 보려면 배송 국가를 선택하세요.",
       "cartTransfer": "계좌이체(−3%)를 원하시나요? 장바구니 내용을 보내주시면 견적 송장을 보내드립니다."},
}
