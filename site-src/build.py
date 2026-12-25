# -*- coding: utf-8 -*-
"""
KARSUKI static site builder.
Assembles shared partials (head/header/footer) + page content into
clean-URL static pages, one folder per page, one language subfolder per
language, with hreflang, canonical, per-page SEO and JSON-LD.

Edit shared chrome in  partials/*.html
Edit data/content     in  this file (DATA section)
Then run              python3 build.py   (or double-click Rebuild.command)
"""
import os, re, json, html, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.abspath(os.path.join(HERE, ".."))          # site root = outputs/
PART = os.path.join(HERE, "partials")

DOMAIN = "https://www.karsuki.com"
UP = "https://www.zetongaraz.com/wp-content/uploads/"      # remote image fallback
OG_DEFAULT = DOMAIN + "/KARSUKI/og-image.jpg"

LANGS = ["en", "ja", "zh", "vi", "th", "ko"]
LANG_META = {
    "en": {"flag": "🇬🇧", "code": "EN", "name": "English",    "locale": "en_US", "hl": "en"},
    "ja": {"flag": "🇯🇵", "code": "JA", "name": "日本語",       "locale": "ja_JP", "hl": "ja"},
    "zh": {"flag": "🇨🇳", "code": "ZH", "name": "中文",         "locale": "zh_CN", "hl": "zh"},
    "vi": {"flag": "🇻🇳", "code": "VI", "name": "Tiếng Việt",  "locale": "vi_VN", "hl": "vi"},
    "th": {"flag": "🇹🇭", "code": "TH", "name": "ไทย",          "locale": "th_TH", "hl": "th"},
    "ko": {"flag": "🇰🇷", "code": "KO", "name": "한국어",        "locale": "ko_KR", "hl": "ko"},
}

# =======================================================================
# DATA — UI strings (en = source of truth; others translated)
# =======================================================================
T = {
"en": {
  "navAbout":"About","navProducts":"Products","navWhy":"Why KARSUKI","navGallery":"Gallery","navContact":"Contact",
  "getQuote":"Get a Quote","contactKarsuki":"Contact KARSUKI",
  "heroEyebrow":"Official Distributor for Asia",
  "heroTitle":'Premium Steel Body Kit<br /><span class="accent-line">for Subaru Icons.</span>',
  "heroSub":"High-grade steel panels manufactured by Zeton Garage for the legendary Subaru Impreza WRC and Subaru 22B Coupe.",
  "exploreProducts":"Explore Products","contactUs":"Contact Us",
  "aboutEyebrow":"About KARSUKI","aboutTitle":"Built for Subaru Purists",
  "aboutP1":"KARSUKI supplies premium steel body panels manufactured by Zeton Garage for the most iconic Subaru models ever built. Every panel is pressed from galvanized sheet steel and shaped from precise scans of original cars.",
  "aboutP2":"Our focus is providing authentic, restoration quality components for Subaru enthusiasts across Asia. Every panel is engineered with hidden-flange welds and true factory geometry, so a build looks and fits exactly as it should.",
  "statPlatforms":"Icon platforms · 22B & WRC","statSteel":"Steel construction","statDist":"Exclusive distribution",
  "prodEyebrow":"The Range","prodTitle":"Steel Panels, Engineered to Fit",
  "prodLead":"A complete metal body program for the Subaru 22B Coupe and WRC Coupe, pressed, flanged and finished to restoration standard.",
  "galleryWord":"Gallery","photosWord":"photos","viewGallery":"View kit & gallery",
  "prodWrcDesc":"The complete WRC S5/6 metal body kit, a full widebody transformation in genuine pressed steel.",
  "prod22bDesc":"The complete pressed steel metal body kit, front fenders and rear quarters scanned from an original 22B.",
  "prodBumpDesc":"FRP composite bumper with carbon reinforcement, epoxy resin and stainless steel hardware.",
  "prodWingDesc":"The iconic 22B rear wing in FRP composite with carbon reinforcement and epoxy resin.",
  "prodFullDesc":"The complete 22B set, every body panel plus the bumpers and rear wing in one order.",
  "soonBig":"Available Soon","inDev":"In development",
  "whyEyebrow":"Why KARSUKI","whyTitle":"The Standard Purists Expect",
  "whyT1":"Official Distributor for Asia","whyD1":"The authorised source for Zeton Garage steel panels across the region, genuine product, direct supply.",
  "whyT2":"Premium Steel Construction","whyD2":"0.8mm Zincore galvanized sheet steel, pressed not moulded, for authentic strength and finish.",
  "whyT3":"Precision Fitment","whyD3":"Digitised from original cars with integrated flanges, so welds stay hidden and panels line up true.",
  "whyT4":"Worldwide Shipping","whyD4":"Crated, protected and shipped to serious builders wherever the project lives.",
  "galleryEyebrow":"Gallery","galleryTitle":"Steel in the Metal","galleryLead":"Real panels, real builds, from raw press to finished widebody.",
  "contactEyebrow":"Contact","contactTitle":"Start Your Build",
  "contactP":"Tell us your platform and specification. We'll confirm availability, lead time and shipping for premium Zeton Garage steel panels anywhere in Asia and beyond.",
  "labelEmail":"Email","labelLocation":"Location",
  "panelTitle":"Official Asia Distribution","panelText":"KARSUKI is the single point of supply for Zeton Garage steel panels across Asia.",
  "rowPlatforms":"Platforms","rowMaterial":"Material","rowFitment":"Fitment","rowShipping":"Shipping","worldwide":"Worldwide",
  "footerTagline":"Official Distributor for Asia. Premium steel body panels by Zeton Garage for the Subaru Impreza WRC and 22B Coupe.",
  # --- new keys for multi-page build ---
  "home":"Home","specification":"Specification","enquireKit":"Enquire about this kit","relatedTitle":"Related products",
  "viewProduct":"View product","backToProducts":"All products","photoWord":"photo",
  "soonNote":"This part is currently in development. Register your interest and we'll let you know the moment it is available.","notifyMe":"Register interest",
  "priceLabel":"Price","fromWord":"from",
  "leadTime":"Made to order · lead time 1–4 weeks · crated and shipped from Poland",
  "payNote":"Pay by card, Apple Pay, Google Pay, PayPal or bank transfer (IBAN). Companies can add their name and VAT number at checkout.",
},
}

# translated UI (from i18n.js) — merged below
_T_TR = {
"ja":{"navAbout":"会社概要","navProducts":"製品","navWhy":"KARSUKIの理由","navGallery":"ギャラリー","navContact":"お問い合わせ","getQuote":"見積もり","contactKarsuki":"KARSUKIに連絡","heroEyebrow":"アジア正規ディストリビューター","heroTitle":'プレミアム スチール ボディキット<br /><span class="accent-line">スバルの名車のために。</span>',"heroSub":"高品質のスチールパネル。Zeton Garage製、伝説のスバル・インプレッサWRCとスバル22Bクーペのために。","exploreProducts":"製品を見る","contactUs":"お問い合わせ","aboutEyebrow":"KARSUKIについて","aboutTitle":"スバル・ピュリストのために","aboutP1":"KARSUKIは、最も象徴的なスバル車のためにZeton Garageが製造するプレミアム・スチール・ボディパネルを供給します。すべてのパネルは亜鉛メッキ鋼板からプレス成形され、実車の精密スキャンをもとに造形されています。","aboutP2":"私たちは、アジアのスバル愛好家に本物のレストア品質パーツを届けることに注力しています。各パネルは隠しフランジ溶接と正確な工場ジオメトリーで設計され、組み上がりもフィットも本来あるべき姿になります。","statPlatforms":"象徴的プラットフォーム · 22B & WRC","statSteel":"スチール構造","statDist":"独占販売","prodEyebrow":"ラインナップ","prodTitle":"精密フィットのスチールパネル","prodLead":"スバル22BクーペとWRCクーペのための完全なメタルボディ・プログラム。プレス、フランジ加工、レストア基準で仕上げ。","galleryWord":"ギャラリー","photosWord":"枚","viewGallery":"キットとギャラリーを見る","prodWrcDesc":"WRC S5/6の完全メタルボディキット。本物のプレス鋼板によるフル・ワイドボディ化。","prod22bDesc":"完全プレス鋼板メタルボディキット。実車22Bをスキャンしたフロントフェンダーとリアクォーター。","prodBumpDesc":"カーボン補強のFRP複合バンパー。エポキシ樹脂とステンレス製フィッティング。","prodWingDesc":"FRP複合材にカーボン補強とエポキシ樹脂を用いた、象徴的な22Bリアウイング。","prodFullDesc":"全ボディパネルにバンパーとリアウイングを加えた、完全な22Bセット。","soonBig":"近日発売","inDev":"開発中","whyEyebrow":"KARSUKIの理由","whyTitle":"ピュリストが求める基準","whyT1":"アジア正規ディストリビューター","whyD1":"この地域におけるZeton Garageスチールパネルの正規供給元。本物の製品を直接供給。","whyT2":"プレミアム・スチール構造","whyD2":"0.8mm Zincore亜鉛メッキ鋼板。成形ではなくプレス。本物の強度と仕上がり。","whyT3":"精密フィッティング","whyD3":"実車をデジタル化し、フランジを一体化。溶接は隠れ、パネルは正確に揃います。","whyT4":"世界配送","whyD4":"梱包・保護のうえ、本気のビルダーへ世界中どこへでも発送します。","galleryEyebrow":"ギャラリー","galleryTitle":"鋼の実物","galleryLead":"実物のパネル、実際のビルド。プレス直後から完成ワイドボディまで。","contactEyebrow":"お問い合わせ","contactTitle":"ビルドを始めよう","contactP":"プラットフォームと仕様をお知らせください。Zeton Garageプレミアム・スチールパネルの在庫・納期・発送を、アジアおよびその先まで確認します。","labelEmail":"メール","labelLocation":"所在地","panelTitle":"アジア正規販売","panelText":"KARSUKIはアジア全域におけるZeton Garageスチールパネルの唯一の供給窓口です。","rowPlatforms":"プラットフォーム","rowMaterial":"素材","rowFitment":"フィット","rowShipping":"配送","worldwide":"世界対応","footerTagline":"アジア正規ディストリビューター。スバル・インプレッサWRCと22BクーペのためのZeton Garage製プレミアム・スチール・ボディパネル。","home":"ホーム","specification":"仕様","enquireKit":"このキットについて問い合わせる","relatedTitle":"関連製品","viewProduct":"製品を見る","backToProducts":"すべての製品","photoWord":"枚","soonNote":"このパーツは現在開発中です。ご興味をご登録いただければ、発売と同時にお知らせします。","notifyMe":"興味を登録","priceLabel":"価格","leadTime":"受注生産・納期1〜4週間・ポーランドから木箱梱包で発送","payNote":"カード、Apple Pay、Google Pay、PayPal、銀行振込（IBAN）でお支払いいただけます。法人のお客様はチェックアウト時に会社名とVAT番号を入力できます。"},
"zh":{"navAbout":"关于","navProducts":"产品","navWhy":"为何选择KARSUKI","navGallery":"图库","navContact":"联系","getQuote":"获取报价","contactKarsuki":"联系KARSUKI","heroEyebrow":"亚洲官方经销商","heroTitle":'顶级钢制车身套件<br /><span class="accent-line">致敬传奇斯巴鲁。</span>',"heroSub":"由Zeton Garage制造的高品质钢制板件，专为传奇的斯巴鲁翼豹WRC与斯巴鲁22B Coupe打造。","exploreProducts":"浏览产品","contactUs":"联系我们","aboutEyebrow":"关于KARSUKI","aboutTitle":"为斯巴鲁纯粹主义者而生","aboutP1":"KARSUKI 供应由 Zeton Garage 制造、面向最具标志性斯巴鲁车型的顶级钢制车身板件。每块板件均由镀锌钢板冲压成型，并依据实车的精密扫描打造。","aboutP2":"我们专注于为亚洲的斯巴鲁爱好者提供正品、复原级部件。每块板件均采用隐藏式翻边焊接与精准的原厂几何造型，令成品外观与装配一如原厂。","statPlatforms":"标志性平台 · 22B & WRC","statSteel":"全钢结构","statDist":"独家分销","prodEyebrow":"产品系列","prodTitle":"钢制板件，精准贴合","prodLead":"面向斯巴鲁22B Coupe与WRC Coupe的完整金属车身方案，冲压、翻边并以复原标准精修。","galleryWord":"图库","photosWord":"张","viewGallery":"查看套件与图库","prodWrcDesc":"完整的WRC S5/6金属车身套件，以真正冲压钢板实现整车宽体改装。","prod22bDesc":"完整的冲压钢制金属车身套件，前翼子板与后翼子板取自原厂22B扫描。","prodBumpDesc":"碳纤维强化的FRP复合保险杠，采用环氧树脂与不锈钢配件。","prodWingDesc":"标志性的22B尾翼，采用FRP复合材料、碳纤维强化与环氧树脂。","prodFullDesc":"完整的22B套装，所有车身板件加上保险杠与尾翼，一次购齐。","soonBig":"即将上市","inDev":"开发中","whyEyebrow":"为何选择KARSUKI","whyTitle":"纯粹主义者期待的标准","whyT1":"亚洲官方经销商","whyD1":"本地区Zeton Garage钢制板件的授权来源，正品，直接供货。","whyT2":"顶级钢制结构","whyD2":"0.8mm Zincore镀锌钢板，冲压而非模压，带来真实的强度与质感。","whyT3":"精准贴合","whyD3":"由实车数字化并集成翻边，焊缝隐藏，板件对位精准。","whyT4":"全球配送","whyD4":"精心装箱、妥善防护，发往世界各地认真打造的车主。","galleryEyebrow":"图库","galleryTitle":"钢铁实感","galleryLead":"真实的板件，真实的改装，从初压到成品宽体。","contactEyebrow":"联系","contactTitle":"开启你的改装","contactP":"告诉我们您的车型与规格，我们将确认Zeton Garage顶级钢制板件的库存、交期与配送，覆盖亚洲及更广地区。","labelEmail":"邮箱","labelLocation":"所在地","panelTitle":"亚洲官方分销","panelText":"KARSUKI是Zeton Garage钢制板件在整个亚洲的唯一供货渠道。","rowPlatforms":"平台","rowMaterial":"材料","rowFitment":"适配","rowShipping":"配送","worldwide":"全球","footerTagline":"亚洲官方经销商。Zeton Garage为斯巴鲁翼豹WRC与22B Coupe打造的顶级钢制车身板件。","home":"首页","specification":"规格","enquireKit":"咨询此套件","relatedTitle":"相关产品","viewProduct":"查看产品","backToProducts":"全部产品","photoWord":"张","soonNote":"该部件正在开发中。登记您的兴趣，一经上市我们将立即通知您。","notifyMe":"登记兴趣","priceLabel":"价格","leadTime":"按订单生产 · 交期1–4周 · 从波兰装箱发货","payNote":"支持银行卡、Apple Pay、Google Pay、PayPal 或银行转账（IBAN）付款。企业客户可在结算时填写公司名称和增值税号。"},
"vi":{"navAbout":"Giới thiệu","navProducts":"Sản phẩm","navWhy":"Vì sao KARSUKI","navGallery":"Thư viện","navContact":"Liên hệ","getQuote":"Nhận báo giá","contactKarsuki":"Liên hệ KARSUKI","heroEyebrow":"Nhà phân phối chính thức tại châu Á","heroTitle":'Bộ thân vỏ thép cao cấp<br /><span class="accent-line">cho biểu tượng Subaru.</span>',"heroSub":"Tấm thép cao cấp do Zeton Garage sản xuất cho Subaru Impreza WRC và Subaru 22B Coupe huyền thoại.","exploreProducts":"Xem sản phẩm","contactUs":"Liên hệ","aboutEyebrow":"Về KARSUKI","aboutTitle":"Dành cho tín đồ Subaru","aboutP1":"KARSUKI cung cấp tấm thân vỏ thép cao cấp do Zeton Garage sản xuất cho những mẫu Subaru biểu tượng nhất. Mỗi tấm được dập từ thép mạ kẽm và tạo hình từ bản quét chính xác của xe thật.","aboutP2":"Chúng tôi tập trung mang đến linh kiện chính hãng, đạt chuẩn phục chế cho người đam mê Subaru khắp châu Á. Mỗi tấm được thiết kế với mối hàn gờ ẩn và hình học đúng chuẩn nhà máy, để xe hoàn thiện trông và lắp vừa đúng như phải thế.","statPlatforms":"Nền tảng biểu tượng · 22B & WRC","statSteel":"Kết cấu thép","statDist":"Phân phối độc quyền","prodEyebrow":"Dòng sản phẩm","prodTitle":"Tấm thép, chuẩn khớp từng chi tiết","prodLead":"Chương trình thân vỏ kim loại hoàn chỉnh cho Subaru 22B Coupe và WRC Coupe, được dập, tạo gờ và hoàn thiện theo chuẩn phục chế.","galleryWord":"Thư viện","photosWord":"ảnh","viewGallery":"Xem bộ kit & thư viện","prodWrcDesc":"Bộ kit thân vỏ kim loại WRC S5/6 hoàn chỉnh, độ widebody trọn gói bằng thép dập nguyên bản.","prod22bDesc":"Bộ kit thân vỏ thép dập hoàn chỉnh, vè trước và hông sau quét từ chiếc 22B nguyên bản.","prodBumpDesc":"Cản FRP composite gia cường sợi carbon, dùng nhựa epoxy và ốc vít thép không gỉ.","prodWingDesc":"Cánh gió sau 22B biểu tượng bằng FRP composite, gia cường carbon và nhựa epoxy.","prodFullDesc":"Trọn bộ 22B: tất cả tấm thân vỏ cùng cản và cánh gió sau trong một đơn hàng.","soonBig":"Sắp có hàng","inDev":"Đang phát triển","whyEyebrow":"Vì sao KARSUKI","whyTitle":"Tiêu chuẩn mà tín đồ mong đợi","whyT1":"Nhà phân phối chính thức tại châu Á","whyD1":"Nguồn cung chính thức tấm thép Zeton Garage trong khu vực, hàng chính hãng, cung cấp trực tiếp.","whyT2":"Kết cấu thép cao cấp","whyD2":"Thép mạ kẽm Zincore 0.8mm, dập chứ không đúc, cho độ bền và hoàn thiện đúng chất.","whyT3":"Lắp khít chính xác","whyD3":"Số hóa từ xe nguyên bản với gờ tích hợp, mối hàn được giấu kín và các tấm khớp chuẩn.","whyT4":"Giao hàng toàn cầu","whyD4":"Đóng thùng, bảo vệ kỹ và gửi đến những người chơi nghiêm túc ở bất cứ đâu.","galleryEyebrow":"Thư viện","galleryTitle":"Thép trong thực tế","galleryLead":"Tấm thật, xe thật, từ lúc mới dập đến widebody hoàn thiện.","contactEyebrow":"Liên hệ","contactTitle":"Bắt đầu dự án của bạn","contactP":"Cho chúng tôi biết dòng xe và thông số của bạn. Chúng tôi sẽ xác nhận tình trạng hàng, thời gian và vận chuyển tấm thép Zeton Garage cao cấp khắp châu Á và hơn thế.","labelEmail":"Email","labelLocation":"Địa điểm","panelTitle":"Phân phối chính thức tại châu Á","panelText":"KARSUKI là đầu mối cung cấp duy nhất tấm thép Zeton Garage khắp châu Á.","rowPlatforms":"Nền tảng","rowMaterial":"Vật liệu","rowFitment":"Độ khớp","rowShipping":"Vận chuyển","worldwide":"Toàn cầu","footerTagline":"Nhà phân phối chính thức tại châu Á. Tấm thân vỏ thép cao cấp của Zeton Garage cho Subaru Impreza WRC và 22B Coupe.","home":"Trang chủ","specification":"Thông số","enquireKit":"Hỏi về bộ kit này","relatedTitle":"Sản phẩm liên quan","viewProduct":"Xem sản phẩm","backToProducts":"Tất cả sản phẩm","photoWord":"ảnh","soonNote":"Chi tiết này đang được phát triển. Hãy đăng ký quan tâm và chúng tôi sẽ báo ngay khi có hàng.","notifyMe":"Đăng ký quan tâm","priceLabel":"Giá","leadTime":"Sản xuất theo đơn · thời gian 1–4 tuần · đóng thùng và gửi từ Ba Lan","payNote":"Thanh toán bằng thẻ, Apple Pay, Google Pay, PayPal hoặc chuyển khoản (IBAN). Doanh nghiệp có thể nhập tên công ty và mã số VAT khi thanh toán."},
"th":{"navAbout":"เกี่ยวกับ","navProducts":"สินค้า","navWhy":"ทำไมต้อง KARSUKI","navGallery":"แกลเลอรี","navContact":"ติดต่อ","getQuote":"ขอใบเสนอราคา","contactKarsuki":"ติดต่อ KARSUKI","heroEyebrow":"ตัวแทนจำหน่ายอย่างเป็นทางการในเอเชีย","heroTitle":'ชุดตัวถังเหล็กระดับพรีเมียม<br /><span class="accent-line">เพื่อ Subaru ในตำนาน</span>',"heroSub":"แผงเหล็กเกรดสูง ผลิตโดย Zeton Garage สำหรับ Subaru Impreza WRC และ Subaru 22B Coupe ในตำนาน","exploreProducts":"ดูสินค้า","contactUs":"ติดต่อเรา","aboutEyebrow":"เกี่ยวกับ KARSUKI","aboutTitle":"สร้างเพื่อคนรัก Subaru ตัวจริง","aboutP1":"KARSUKI จัดจำหน่ายแผงตัวถังเหล็กระดับพรีเมียมที่ผลิตโดย Zeton Garage สำหรับรถ Subaru ที่เป็นสัญลักษณ์ที่สุด ทุกแผงขึ้นรูปจากเหล็กชุบสังกะสีและออกแบบจากการสแกนรถจริงอย่างแม่นยำ","aboutP2":"เรามุ่งมอบชิ้นส่วนแท้ระดับงานบูรณะให้แก่คนรัก Subaru ทั่วเอเชีย ทุกแผงออกแบบด้วยรอยเชื่อมแบบซ่อนขอบและรูปทรงตรงตามโรงงาน เพื่อให้งานออกมาสวยและพอดีอย่างที่ควรเป็น","statPlatforms":"แพลตฟอร์มระดับไอคอน · 22B & WRC","statSteel":"โครงสร้างเหล็ก","statDist":"จัดจำหน่ายแต่เพียงผู้เดียว","prodEyebrow":"กลุ่มสินค้า","prodTitle":"แผงเหล็กที่ออกแบบให้พอดี","prodLead":"โปรแกรมตัวถังโลหะครบชุดสำหรับ Subaru 22B Coupe และ WRC Coupe ขึ้นรูป ทำขอบ และเก็บงานตามมาตรฐานงานบูรณะ","galleryWord":"แกลเลอรี","photosWord":"รูป","viewGallery":"ดูชุดและแกลเลอรี","prodWrcDesc":"ชุดตัวถังโลหะ WRC S5/6 แบบครบชุด แปลงร่างไวด์บอดี้เต็มรูปแบบด้วยเหล็กปั๊มแท้","prod22bDesc":"ชุดตัวถังโลหะเหล็กปั๊มครบชุด แก้มหน้าและบังโคลนหลังสแกนจาก 22B คันจริง","prodBumpDesc":"กันชนคอมโพสิต FRP เสริมคาร์บอน ใช้เรซินอีพ็อกซีและอุปกรณ์ยึดสแตนเลส","prodWingDesc":"สปอยเลอร์หลัง 22B อันเป็นเอกลักษณ์ จากคอมโพสิต FRP เสริมคาร์บอนและเรซินอีพ็อกซี","prodFullDesc":"ชุด 22B แบบครบ ทุกแผงตัวถัง พร้อมกันชนและสปอยเลอร์หลัง ในออร์เดอร์เดียว","soonBig":"เร็ว ๆ นี้","inDev":"กำลังพัฒนา","whyEyebrow":"ทำไมต้อง KARSUKI","whyTitle":"มาตรฐานที่คนรักตัวจริงคาดหวัง","whyT1":"ตัวแทนจำหน่ายอย่างเป็นทางการในเอเชีย","whyD1":"แหล่งจำหน่ายแผงเหล็ก Zeton Garage อย่างเป็นทางการในภูมิภาค สินค้าแท้ ส่งตรง","whyT2":"โครงสร้างเหล็กพรีเมียม","whyD2":"เหล็กชุบสังกะสี Zincore 0.8 มม. ขึ้นรูปด้วยการปั๊มไม่ใช่การหล่อ เพื่อความแข็งแรงและงานเก็บที่แท้จริง","whyT3":"การประกอบที่แม่นยำ","whyD3":"ทำดิจิทัลจากรถจริงพร้อมขอบพับในตัว รอยเชื่อมจึงถูกซ่อนและแผงเรียงตรงพอดี","whyT4":"จัดส่งทั่วโลก","whyD4":"บรรจุลัง ป้องกันอย่างดี และจัดส่งถึงนักสร้างตัวจริงทุกที่ที่โปรเจกต์อยู่","galleryEyebrow":"แกลเลอรี","galleryTitle":"เหล็กของจริง","galleryLead":"แผงจริง งานสร้างจริง ตั้งแต่แผ่นปั๊มดิบจนถึงไวด์บอดี้ที่เสร็จสมบูรณ์","contactEyebrow":"ติดต่อ","contactTitle":"เริ่มโปรเจกต์ของคุณ","contactP":"บอกแพลตฟอร์มและสเปกของคุณ แล้วเราจะยืนยันสถานะสินค้า ระยะเวลา และการจัดส่งแผงเหล็ก Zeton Garage ระดับพรีเมียมทั่วเอเชียและไกลกว่านั้น","labelEmail":"อีเมล","labelLocation":"ที่ตั้ง","panelTitle":"การจัดจำหน่ายอย่างเป็นทางการในเอเชีย","panelText":"KARSUKI คือจุดจัดจำหน่ายแผงเหล็ก Zeton Garage เพียงหนึ่งเดียวทั่วเอเชีย","rowPlatforms":"แพลตฟอร์ม","rowMaterial":"วัสดุ","rowFitment":"การประกอบ","rowShipping":"การจัดส่ง","worldwide":"ทั่วโลก","footerTagline":"ตัวแทนจำหน่ายอย่างเป็นทางการในเอเชีย แผงตัวถังเหล็กระดับพรีเมียมจาก Zeton Garage สำหรับ Subaru Impreza WRC และ 22B Coupe","home":"หน้าแรก","specification":"ข้อมูลจำเพาะ","enquireKit":"สอบถามเกี่ยวกับชุดนี้","relatedTitle":"สินค้าที่เกี่ยวข้อง","viewProduct":"ดูสินค้า","backToProducts":"สินค้าทั้งหมด","photoWord":"รูป","soonNote":"ชิ้นส่วนนี้กำลังอยู่ระหว่างการพัฒนา ลงทะเบียนความสนใจไว้ แล้วเราจะแจ้งให้ทราบทันทีที่วางจำหน่าย","notifyMe":"ลงทะเบียนความสนใจ","priceLabel":"ราคา","leadTime":"ผลิตตามสั่ง · ระยะเวลา 1–4 สัปดาห์ · บรรจุลังและจัดส่งจากโปแลนด์","payNote":"ชำระด้วยบัตร, Apple Pay, Google Pay, PayPal หรือโอนเงินผ่านธนาคาร (IBAN) ลูกค้าบริษัทสามารถกรอกชื่อบริษัทและเลขประจำตัวผู้เสียภาษีได้ตอนชำระเงิน"},
"ko":{"navAbout":"소개","navProducts":"제품","navWhy":"왜 KARSUKI인가","navGallery":"갤러리","navContact":"문의","getQuote":"견적 요청","contactKarsuki":"KARSUKI 문의","heroEyebrow":"아시아 공식 유통사","heroTitle":'프리미엄 스틸 바디 키트<br /><span class="accent-line">스바루 아이콘을 위해.</span>',"heroSub":"전설적인 스바루 임프레자 WRC와 스바루 22B 쿠페를 위한 Zeton Garage 제작 고급 스틸 패널.","exploreProducts":"제품 보기","contactUs":"문의하기","aboutEyebrow":"KARSUKI 소개","aboutTitle":"스바루 순수주의자를 위해","aboutP1":"KARSUKI는 가장 상징적인 스바루 모델을 위해 Zeton Garage가 제작한 프리미엄 스틸 바디 패널을 공급합니다. 모든 패널은 아연도금 강판을 프레스로 성형하고 실제 차량의 정밀 스캔을 바탕으로 만듭니다.","aboutP2":"우리는 아시아 전역의 스바루 애호가에게 정품 복원 등급 부품을 제공하는 데 집중합니다. 모든 패널은 숨겨진 플랜지 용접과 정확한 공장 지오메트리로 설계되어, 완성된 차량이 마땅히 그래야 할 모습과 핏을 갖춥니다.","statPlatforms":"아이코닉 플랫폼 · 22B & WRC","statSteel":"스틸 구조","statDist":"독점 유통","prodEyebrow":"제품 라인업","prodTitle":"정확한 핏을 위한 스틸 패널","prodLead":"스바루 22B 쿠페와 WRC 쿠페를 위한 완전한 메탈 바디 프로그램. 프레스, 플랜지 가공, 복원 기준 마감.","galleryWord":"갤러리","photosWord":"장","viewGallery":"키트 및 갤러리 보기","prodWrcDesc":"정품 프레스 강판으로 완성하는 풀 와이드바디, WRC S5/6 완전 메탈 바디 키트.","prod22bDesc":"실제 22B를 스캔한 프런트 펜더와 리어 쿼터, 완전한 프레스 강판 메탈 바디 키트.","prodBumpDesc":"카본 보강 FRP 컴포지트 범퍼, 에폭시 레진과 스테인리스 하드웨어.","prodWingDesc":"카본 보강과 에폭시 레진을 적용한 상징적인 22B 리어 윙, FRP 컴포지트.","prodFullDesc":"모든 바디 패널에 범퍼와 리어 윙까지 더한 완전한 22B 세트.","soonBig":"출시 예정","inDev":"개발 중","whyEyebrow":"왜 KARSUKI인가","whyTitle":"순수주의자가 기대하는 기준","whyT1":"아시아 공식 유통사","whyD1":"역내 Zeton Garage 스틸 패널의 공식 공급처. 정품, 직접 공급.","whyT2":"프리미엄 스틸 구조","whyD2":"0.8mm Zincore 아연도금 강판, 몰딩이 아닌 프레스 방식으로 진정한 강도와 마감.","whyT3":"정밀 피팅","whyD3":"실제 차량을 디지털화하고 플랜지를 일체화하여 용접부는 감춰지고 패널은 정확히 정렬됩니다.","whyT4":"전 세계 배송","whyD4":"견고히 포장하고 보호하여, 프로젝트가 있는 곳 어디로든 진지한 빌더에게 배송합니다.","galleryEyebrow":"갤러리","galleryTitle":"강철, 그 실체","galleryLead":"진짜 패널, 진짜 빌드. 프레스 직후부터 완성된 와이드바디까지.","contactEyebrow":"문의","contactTitle":"당신의 빌드를 시작하세요","contactP":"차종과 사양을 알려주세요. Zeton Garage 프리미엄 스틸 패널의 재고, 리드타임, 배송을 아시아 및 그 너머까지 확인해 드립니다.","labelEmail":"이메일","labelLocation":"위치","panelTitle":"아시아 공식 유통","panelText":"KARSUKI는 아시아 전역에서 Zeton Garage 스틸 패널의 단일 공급 창구입니다.","rowPlatforms":"플랫폼","rowMaterial":"소재","rowFitment":"피팅","rowShipping":"배송","worldwide":"전 세계","footerTagline":"아시아 공식 유통사. 스바루 임프레자 WRC와 22B 쿠페를 위한 Zeton Garage 프리미엄 스틸 바디 패널.","home":"홈","specification":"사양","enquireKit":"이 키트 문의하기","relatedTitle":"관련 제품","viewProduct":"제품 보기","backToProducts":"전체 제품","photoWord":"장","soonNote":"이 부품은 현재 개발 중입니다. 관심을 등록해 주시면 출시되는 즉시 알려드리겠습니다.","notifyMe":"관심 등록","priceLabel":"가격","leadTime":"주문 제작 · 리드타임 1–4주 · 폴란드에서 크레이트 포장 발송","payNote":"카드, Apple Pay, Google Pay, PayPal 또는 은행 송금(IBAN)으로 결제할 수 있습니다. 법인 고객은 결제 시 회사명과 VAT 번호를 입력할 수 있습니다."},
}
for _l, _d in _T_TR.items():
    T[_l] = _d

# order form strings + settings (site-src/order_i18n.py)
import order_i18n as OI
for _l, _d in OI.T.items():
    T.setdefault(_l, {}).update(_d)

# =======================================================================
# DATA — products (en source) + per-language kit translations
# =======================================================================
KITS = {
"kit22b": {
  "slug":"22b-body-kit","order":2,"card":"metalbodykit22b.jpg","hero":"metalbodykit22b.jpg",
  "platform":"Subaru Impreza 22B","blurb":"prod22bDesc",
  "eyebrow":"Metal Bodykit · 22B","title":"22B Body Kit","tag":"22B METAL KIT / 部品",
  "desc":[
    "Metal pressed body panels for the Subaru Impreza 22B, formed on a hydraulic press and designed from 3D scans of a genuine 22B (unit 337/400). Rear quarters and front fenders are offered as separate components.",
    "Made from 0.8&nbsp;mm Zincore galvanized sheet steel and engineered for straightforward fitment. Integrated flanges keep the welds in hidden areas, so only the rear pillar needs proper welding.",
    "Rear quarters are in production and on sale; front fenders launched in early 2026, with the WRC kit following through 2026."],
  "specs":[["Material","0.8mm Zincore steel"],["Method","Hydraulic press"],["Source","Scan of unit 337/400"],["Panels","Front fenders · rear quarters"]],
  "images":["2025/06/metalbodykit22b.jpg","2025/06/22b-1024x948.jpg","2025/06/frontfender-oem-1024x809.jpg","2025/06/Zrzut-ekranu-2025-06-07-183958-1024x655.png","2025/06/Zrzut-ekranu-2025-06-07-183833-1024x696.png","2025/06/WhatsApp-Image-2025-03-13-at-06.41.59-1024x562.jpeg","2025/06/WhatsApp-Image-2025-03-29-at-06.52.46.jpeg","2025/06/WhatsApp-Image-2025-03-27-at-09.36.18.jpeg","2025/07/WhatsApp-Image-2025-06-30-at-14.24.38.jpeg","2025/07/WhatsApp-Image-2025-06-30-at-14.25.14.jpeg","2025/06/WhatsApp-Image-2025-04-23-at-09.03.11-1024x768.jpeg","2025/06/WhatsApp-Image-2025-05-09-at-19.11.31-1024x768.jpeg","2025/06/WhatsApp-Image-2025-05-09-at-19.11.32-1024x768.jpeg","2025/06/WhatsApp-Image-2025-06-05-at-10.07.51-1024x768.jpeg","2025/06/WhatsApp-Image-2025-06-05-at-10.07.49-1024x768.jpeg","2025/06/WhatsApp-Image-2025-06-05-at-10.07.48-1024x768.jpeg","2025/07/WhatsApp-Image-2025-07-03-at-10.08.46-768x1024.jpeg","2025/07/IMG20250716095554-768x1024.jpg","2025/07/IMG20250716095736-768x1024.jpg","2025/07/IMG20250716090607-768x1024.jpg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-1-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-2-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-3-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-4-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-5-1024x678.jpeg","2026/02/WhatsApp-Image-2026-02-13-at-15.59.13-1024x722.jpeg","2026/02/634614009_1433716545217169_4881823062694439450_n-768x1024.jpg"]},
"wrc": {
  "slug":"wrc-body-kit","order":1,"card":"wrc-1.jpg","hero":"wrc-1.jpg",
  "platform":"Subaru Impreza WRC S5/6","blurb":"prodWrcDesc",
  "eyebrow":"Metal Bodykit · WRC","title":"WRC Body Kit","tag":"WRC METAL KIT / 部品",
  "desc":[
    "Metal pressed body panels for the Subaru Impreza WRC (S5/6), sharing the same hydraulic-press process and 0.8&nbsp;mm Zincore galvanized steel as the 22B program, shaped to the WRC's wider rally arches.",
    "Front fenders and rear quarters are produced as separate, fitment-ready components with integrated flanges, so welds stay in hidden areas for a clean, restoration-grade result.",
    "Development ran through 2026, with global sales of the WRC kit opening in 2026 via official distribution partners."],
  "specs":[["Material","0.8mm Zincore steel"],["Method","Hydraulic press"],["Platform","Impreza WRC S5/6"],["Panels","Front fenders · rear quarters"]],
  "images":["2026/06/wrc-1.jpg","2026/06/kitwrc.jpg","2026/06/fenders.jpg","2026/06/419072d9-2e57-4401-a438-0ae9a6dc8e16-768x1024.jpeg","2026/06/d4132633-6b3a-4ff9-8022-0daaf45da881-1024x576.jpeg","2026/06/b3a95954-872e-41d7-b7a5-fd87875ebfc7-1024x576.jpeg","2026/06/5392d458-39d9-40e4-bc0c-690f16f164ba-1024x549.jpeg","2026/06/0cba216d-e824-4ad9-988a-f9e4cfc1dc02-1024x768.jpeg","2026/06/7f5795f5-9a1d-4921-baae-93a62af5eeb2-1024x731.jpeg","2026/06/fb476c1a-5046-4f49-b88e-9cc794a42e1e-1024x709.jpeg","2026/06/45bab6ac-e741-47ba-8a92-e1a3e7a9c117-1024x459.jpeg","2026/06/2339e8d2-c222-4ea8-8234-c5254866be1b-1024x588.jpeg","2026/06/a6fb5d7d-ac1d-460f-81bc-ddaa2098fb02.jpeg","2026/06/722d38e9-31dc-4d23-84d1-d86fa5058371.jpeg","2026/06/745b04f4-f0ec-40e8-8839-29b4def2ad71-1024x606.jpeg","2026/06/31fa2490-882a-4e24-904a-08f9db131a6d.jpeg","2026/06/WhatsApp-Image-2026-02-11-at-06.09.24.jpeg","2026/06/rghbt.jpg","2026/06/hj.jpg","2026/06/casting.jpg","2026/06/WhatsApp-Image-2026-03-28-at-15.06.54-1024x768.jpeg","2026/06/tfygh-1024x602.jpg","2026/06/WhatsApp-Image-2026-03-24-at-11.42.36-1024x768.jpeg","2026/06/WhatsApp-Image-2026-04-20-at-12.17.51-1024x537.jpeg","2026/06/WhatsApp-Image-2026-04-20-at-12.02.16-1024x576.jpeg","2026/06/u6tyuh-1024x638.jpg","2026/06/a52d7e19-f114-495b-a228-6a8d1b1050e7-1024x768.jpeg","2026/06/WhatsApp-Image-2026-04-08-at-17.40.04-1024x576.jpeg","2026/06/WhatsApp-Image-2026-04-08-at-17.40.04-1-1024x576.jpeg","2026/06/IMG20260611122556-576x1024.jpg","2026/06/IMG20260611122502-576x1024.jpg","2026/06/IMG20260611122455-576x1024.jpg"]},
"bumpers": {
  "slug":"22b-bumpers","order":3,"card":"bumper6.jpg","hero":"bumper6.jpg",
  "platform":"Subaru Impreza 22B","blurb":"prodBumpDesc",
  "eyebrow":"Bumpers · 22B","title":"22B Bumpers","tag":"22B BUMPERS / バンパー",
  "desc":[
    "Our bumpers are made from FRP (Fibreglass Reinforced Plastic) composite, with additional carbon-fibre reinforcement in the areas most exposed to deformation. This gives significantly greater rigidity while keeping the weight sensible.",
    "They are produced with high-quality epoxy resin, which offers greater mechanical strength, better dimensional stability and higher crack resistance than standard polyester-resin parts. All mounting hardware is stainless steel, for excellent corrosion resistance and a long service life.",
    "Kit contents: the bumper, fog-light blanks and a complete set of mounts. Meshes, indicators and the Subaru emblem are not included. Transfer them from your original bumper or buy them separately.",
    "Each bumper is hand-finished and, like most high-quality aftermarket parts for sports cars, needs standard test-fitting and preparation before painting.",
    "The bumpers are shipped in black; preparation for painting is carried out on your side."],
  "specs":[["Material","FRP + carbon fibre"],["Resin","Epoxy"],["Hardware","Stainless steel"],["In the kit","Bumper, fog blanks, mounts"]],
  "images":["bumper6.jpg","bumper1.jpg","bumper2.jpg","bumper3.jpg","bumper4.jpg","bumper5.jpg","bumper7.jpg","bumper8.jpg","bumper9.jpg"]},
"wing": {
  "slug":"22b-wing","order":4,"card":"spoiler-card.jpg","hero":"spoiler1.jpg",
  "platform":"Subaru Impreza 22B","blurb":"prodWingDesc",
  "eyebrow":"Wing · 22B","title":"22B Wing","tag":"22B WING / ウイング",
  "desc":[
    "The rear wing is moulded from FRP (Fibreglass Reinforced Plastic), with extra carbon-fibre laid into the highest-stress zones. The result is a noticeably stiffer spoiler that still keeps its mass in check.",
    "We build it up with premium epoxy resin instead of ordinary polyester, so the part gains better mechanical strength, tighter dimensional accuracy and improved resistance to cracking over time. Every fastener supplied is stainless steel, keeping corrosion away and the service life long.",
    "The wing arrives with its complete stainless mounting set. Any original trim or badges should be reused from your car or sourced separately.",
    "As with all our hand-finished motorsport parts, the spoiler needs a routine test-fit and surface prep before it goes to paint.",
    "It ships in white, and the final preparation for paint is handled on your side."],
  "specs":[["Material","FRP + carbon fibre"],["Resin","Epoxy"],["Hardware","Stainless steel"],["Finish","Shipped in white"]],
  "images":["spoiler1.jpg","spoiler2.jpg","spoiler3.jpg","spoiler4.jpg"]},
"fullset": {
  "slug":"22b-full-set","order":5,"card":"fullset.jpg","hero":"fullset.jpg",
  "platform":"Subaru Impreza 22B","blurb":"prodFullDesc",
  "eyebrow":"Full Set · 22B","title":"22B Full Set","tag":"22B FULL SET / フルセット",
  "desc":[
    "The 22B Full Set is the complete package: every body panel together with the bumpers and the rear wing, so a single order covers the entire 22B transformation.",
    "The body panels, the front fenders and rear quarters, are pressed from 0.8&nbsp;mm Zincore galvanized steel and scanned from an original 22B, with integrated flanges that keep the welds hidden and every line true.",
    "The front and rear bumpers and the rear wing are moulded from FRP composite, reinforced with carbon fibre in the high-stress areas and built up with high-quality epoxy resin for strength and stiffness at a sensible weight. All mounting hardware is stainless steel.",
    "Meshes, indicators and the Subaru emblem are not included and should be transferred from your original parts or bought separately.",
    "The composite parts are supplied unpainted, the bumpers in black and the wing in white; every piece is hand-finished and needs standard test-fitting and surface preparation before paint, which is carried out on your side."],
  "specs":[["Includes","Fenders, quarters, bumpers, wing"],["Panels","0.8mm Zincore steel"],["Composite","FRP + carbon, epoxy"],["Hardware","Stainless steel"]],
  "images":["fullset.jpg","2025/06/metalbodykit22b.jpg","bumper6.jpg","spoiler1.jpg","2026/02/WhatsApp-Image-2026-02-13-at-14.40.32-1024x678.jpeg"]},
}
KITS["skirts"] = {
  "slug":"22b-side-skirts","order":6,"card":"skirts1.jpg","hero":"skirts1.jpg",
  "platform":"Subaru Impreza 22B","blurb":"prodSkirtDesc",
  "eyebrow":"Side Skirts · 22B","title":"22B Side Skirts","tag":"22B SIDE SKIRTS / サイドスカート",
  "desc":[
    "Side skirts for the Subaru Impreza 22B, reproduced 1:1 from the original part: every line, step and notch follows the factory skirt, so they fit exactly where the originals sit.",
    "They are moulded from FRP (Fibreglass Reinforced Plastic) with extra carbon-fibre reinforcement in the areas that take the most stress. The result is a stiff, durable skirt that holds its shape while staying light.",
    "Built to the highest standard and hand-finished with the same attention to detail as every KARSUKI part. Each set is checked before it leaves the workshop.",
    "The set includes the left and right skirt, both end caps and a complete kit of clips and mounting brackets for the original mounting points. Like all hand-finished composite parts, they need a standard test-fit and surface preparation before paint."],
  "specs":[["Material","FRP + carbon fibre"],["Fit","1:1 to the original"],["In the set","Left + right, end caps"],["Mounting","Full clip & bracket kit"]],
  "images":["skirts1.jpg","skirts2.jpg","skirts3.jpg","skirts4.jpg"]}
PRODUCT_ORDER = ["wrc","kit22b","bumpers","wing","fullset","skirts"]
# products shown with the New Year promo (old price struck through); others show a "New" tag
SALE_KIDS = {"wrc","kit22b","bumpers","wing","fullset"}

# Prices (display strings).
PRICES = {
    "wrc":     "€9,900",
    "kit22b":  "€8,900",
    "bumpers": "Front €1,000 · Rear €900",
    "wing":    "€1,700",
    "fullset": "€11,500",
    "skirts":  "€800",
}
# New Year -10% sale display prices (old price shown struck-through)
PRICES_NEW = {
    "wrc":     "€8,910",
    "kit22b":  "€8,010",
    "bumpers": "Front €900 · Rear €810",
    "wing":    "€1,530",
    "fullset": "€10,350",
    "skirts":  "€800",
}
SALE_TAG = "New Year &#8722;10&#37;"

# =======================================================================
# SHOP — Shopify Buy Button (Add to cart + cart on karsuki.com)
# Paste the two values from the Buy Button embed code (Shopify admin ->
# Sales channels -> Buy Button -> any button -> copy code):
#   domain: '....myshopify.com'   storefrontAccessToken: '....'
# Leave empty to keep the site in "Enquire" mode. Product handles in Shopify
# must equal the page slugs (the CSV from shopify_export.py does that).
# =======================================================================
SHOP_DOMAIN = ""
SHOP_TOKEN  = ""
SHOP_TEXT = {
 "en": {"add":"Add to cart","checkout":"Checkout","cartTitle":"Cart","total":"Subtotal","empty":"Your cart is empty.","notice":"Shipping and taxes are calculated at checkout."},
 "ja": {"add":"カートに追加","checkout":"購入手続きへ","cartTitle":"カート","total":"小計","empty":"カートは空です。","notice":"送料と税金はチェックアウト時に計算されます。"},
 "zh": {"add":"加入购物车","checkout":"去结算","cartTitle":"购物车","total":"小计","empty":"购物车为空。","notice":"运费和税费将在结算时计算。"},
 "vi": {"add":"Thêm vào giỏ","checkout":"Thanh toán","cartTitle":"Giỏ hàng","total":"Tạm tính","empty":"Giỏ hàng trống.","notice":"Phí vận chuyển và thuế được tính khi thanh toán."},
 "th": {"add":"เพิ่มลงตะกร้า","checkout":"ชำระเงิน","cartTitle":"ตะกร้าสินค้า","total":"ยอดรวมย่อย","empty":"ตะกร้าว่างเปล่า","notice":"ค่าจัดส่งและภาษีจะคำนวณเมื่อชำระเงิน"},
 "ko": {"add":"장바구니에 담기","checkout":"결제하기","cartTitle":"장바구니","total":"소계","empty":"장바구니가 비어 있습니다.","notice":"배송비와 세금은 결제 시 계산됩니다."},
}
def shop_live():
    return bool(SHOP_DOMAIN and SHOP_TOKEN)

def shop_cfg(lang):
    if not shop_live():
        return "null"
    return json.dumps({"domain": SHOP_DOMAIN, "token": SHOP_TOKEN, "lang": lang,
                       "text": SHOP_TEXT.get(lang, SHOP_TEXT["en"])}, ensure_ascii=False)

# Numeric price data for JSON-LD offers (currency EUR) — discounted sale price.
CURRENCY = "EUR"
PRICE_DATA = {
    "wrc":     {"low": "3564", "high": "8910", "count": "3"},
    "kit22b":  {"low": "3204", "high": "8010", "count": "3"},
    "bumpers": {"low": "810", "high": "900"},
    "wing":    {"price": "1530"},
    "fullset": {"price": "10350"},
    "skirts":  {"price": "800"},
}

def offers_ld(kid, url):
    pd = PRICE_DATA[kid]
    if "price" in pd:
        return {"@type": "Offer", "priceCurrency": CURRENCY, "price": pd["price"],
                "availability": "https://schema.org/InStock", "url": url}
    return {"@type": "AggregateOffer", "priceCurrency": CURRENCY,
            "lowPrice": pd["low"], "highPrice": pd["high"], "offerCount": pd.get("count", "2"),
            "availability": "https://schema.org/InStock", "url": url}

# per-language kit translations (eyebrow, desc, specs) from kit-i18n.js
import kit_i18n_data as _kd
KITS_I18N = _kd.DATA
import skirts_i18n as _sk
import cart_i18n as CI
for _l, _d in CI.T.items():
    T.setdefault(_l, {}).update(_d)
for _l, _d in _sk.KIT.items():
    KITS_I18N.setdefault(_l, {})["skirts"] = _d
for _l, _d in _sk.T.items():
    T.setdefault(_l, {}).update(_d)
# homepage "restoration" hero (assets/hero-restore.js)
_HERO_T = {
 "en": ("Before", "After", "Every legend starts somewhere.", "Pressed steel. Scanned from an original 22B.",
        "0.8 mm Zincore · hydraulic press · hidden flange welds", "Move", "Drag",
        "Rusty old narrow-body Subaru Impreza coupe before restoration", "Restored blue Subaru Impreza 22B widebody with gold wheels"),
 "ja": ("ビフォー", "アフター", "どんな伝説にも、始まりがある。", "プレス鋼板。実車の22Bをスキャン。",
        "0.8mm Zincore · 油圧プレス · 隠しフランジ溶接", "動かす", "スワイプ",
        "レストア前の錆びたナローボディのスバル・インプレッサ クーペ", "レストア後の青いスバル・インプレッサ 22B ワイドボディとゴールドホイール"),
 "zh": ("改装前", "改装后", "每个传奇，都有起点。", "冲压钢板，扫描自原厂22B。",
        "0.8mm Zincore · 液压冲压 · 隐藏式翻边焊接", "移动", "滑动",
        "修复前锈迹斑斑的窄体斯巴鲁翼豹双门轿跑", "修复后的蓝色斯巴鲁翼豹22B宽体，配金色轮毂"),
 "vi": ("Trước", "Sau", "Huyền thoại nào cũng có điểm khởi đầu.", "Thép dập. Quét từ chiếc 22B nguyên bản.",
        "Zincore 0,8 mm · máy ép thủy lực · mối hàn gờ ẩn", "Di chuột", "Vuốt",
        "Subaru Impreza coupe thân hẹp cũ kỹ, gỉ sét trước khi phục chế", "Subaru Impreza 22B widebody màu xanh sau phục chế, mâm vàng"),
 "th": ("ก่อน", "หลัง", "ทุกตำนานมีจุดเริ่มต้น", "เหล็กปั๊มขึ้นรูป สแกนจาก 22B คันจริง",
        "Zincore 0.8 มม. · ปั๊มไฮดรอลิก · ซ่อนรอยเชื่อมที่ขอบพับ", "เลื่อนเมาส์", "ปัด",
        "Subaru Impreza คูเป้ตัวถังแคบคันเก่าขึ้นสนิมก่อนบูรณะ", "Subaru Impreza 22B ไวด์บอดี้สีน้ำเงินหลังบูรณะ ล้อสีทอง"),
 "ko": ("비포", "애프터", "모든 전설에는 시작이 있다.", "프레스 강판. 실제 22B를 스캔했습니다.",
        "0.8mm Zincore · 유압 프레스 · 숨김 플랜지 용접", "움직여 보세요", "밀어 보세요",
        "복원 전 녹슨 내로우 바디 스바루 임프레자 쿠페", "복원을 마친 파란색 스바루 임프레자 22B 와이드바디와 골드 휠"),
}
for _l, _v in _HERO_T.items():
    T.setdefault(_l, {}).update(dict(zip(
        ("hrBefore", "hrAfter", "hrS1", "hrS2", "hrS2spec", "hrMove", "hrDrag", "hrAltBefore", "hrAltAfter"), _v)))
_SPLIT_T = {"en": ("Only front", "Only rear"), "ja": ("フロントのみ", "リアのみ"), "zh": ("仅前翼子板", "仅后翼子板"),
            "vi": ("Chỉ vè trước", "Chỉ hông sau"), "th": ("เฉพาะแก้มหน้า", "เฉพาะบังโคลนหลัง"), "ko": ("프런트만", "리어만")}
for _l, _g in {"en": "Gadget Shop", "ja": "グッズショップ", "zh": "周边商店", "vi": "Shop phụ kiện", "th": "Gadget Shop", "ko": "굿즈 숍"}.items():
    T.setdefault(_l, {})["gadgetShop"] = _g
for _l, (_f, _r) in _SPLIT_T.items():
    T.setdefault(_l, {}).update({"onlyFront": _f, "onlyRear": _r})

# =======================================================================
# HELPERS
# =======================================================================
def t(lang, key):
    d = T.get(lang) or {}
    if key in d and d[key] is not None:
        return d[key]
    return T["en"].get(key, key)

def tkit(lang, kid, field):
    if lang != "en":
        tr = KITS_I18N.get(lang, {}).get(kid)
        if tr and tr.get(field) is not None:
            return tr[field]
    return KITS[kid][field]

def esc(s):
    return html.escape(str(s), quote=True)

def page_url(lang, slug):
    """Return absolute-from-root path, e.g. '/', '/22b-body-kit/', '/ja/', '/ja/22b-body-kit/'."""
    parts = []
    if lang != "en":
        parts.append(lang)
    if slug:
        parts.append(slug)
    p = "/" + "/".join(parts)
    if not p.endswith("/"):
        p += "/"
    return p

def canon(lang, slug):
    return DOMAIN + page_url(lang, slug)

def img_local(p):
    return "/KARSUKI/" + p.split("/")[-1]

def img_remote(p):
    return UP + p

# light WebP copies made by web_images.py: t = 176 px, 400, 800, l = full size
def web(p, size):
    s = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(p.split("/")[-1])[0].lower()).strip("-")
    f = "/assets/img/%s-%s.webp" % (s, size)
    if not os.path.exists(os.path.join(OUT, f.lstrip("/"))):
        raise SystemExit("No light copy of %s - run web_images.py first (see README)" % p)
    return f

# slideshow photos used by script.js (web_images.py converts these too)
EXTRA_IMAGES = ["6.jpg", "7.jpg", "8.jpg", "10.jpg", "11.jpg",
    "wrc-1.jpg", "metalbodykit22b.jpg",
    "0cba216d-e824-4ad9-988a-f9e4cfc1dc02-1024x768.jpeg", "fb476c1a-5046-4f49-b88e-9cc794a42e1e-1024x709.jpeg",
    "7f5795f5-9a1d-4921-baae-93a62af5eeb2-1024x731.jpeg", "b3a95954-872e-41d7-b7a5-fd87875ebfc7-1024x576.jpeg",
    "745b04f4-f0ec-40e8-8839-29b4def2ad71-1024x606.jpeg"]

def gadget_btn():
    if CI.GADGET_SHOP_READY:
        return '<a href="%s/" class="btn btn-sm btn-primary nav-cta">{{t:gadgetShop}}</a>' % CI.SHOP_URL
    return '<button type="button" class="btn btn-sm btn-primary nav-cta is-soon" aria-disabled="true" data-soon="{{t:soonBadge}}">{{t:gadgetShop}}</button>'

def gadget_footer():
    return '<a href="%s/">KARSUKI Shop – T-shirts, hoodies, hats &amp; air fresheners</a>' % CI.SHOP_URL if CI.GADGET_SHOP_READY else ""

def gadget_menu():
    if CI.GADGET_SHOP_READY:
        return '<a href="%s/">{{t:gadgetShop}}</a>' % CI.SHOP_URL
    return '<a class="is-soon" aria-disabled="true">{{t:gadgetShop}} <small>{{t:soonBadge}}</small></a>'

# =======================================================================
# PARTIAL LOADING + RENDER
# =======================================================================
with open(os.path.join(PART, "head.html"), encoding="utf-8") as f:   HEAD = f.read()
with open(os.path.join(PART, "header.html"), encoding="utf-8") as f: HEADER = f.read()
with open(os.path.join(PART, "footer.html"), encoding="utf-8") as f: FOOTER = f.read()

def lang_switch(lang, slug):
    m = LANG_META[lang]
    items = []
    for L in LANGS:
        meta = LANG_META[L]
        sel = "true" if L == lang else "false"
        items.append(
            '<li><a role="option" aria-selected="%s" hreflang="%s" href="%s"><span class="lf">%s</span> %s</a></li>'
            % (sel, meta["hl"], page_url(L, slug), meta["flag"], meta["name"]))
    return (
      '<div class="lang-switch" id="langSwitch">'
      '<button class="lang-btn" id="langBtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Change language">'
      '<span class="lang-flag" id="langFlag">%s</span><span class="lang-code" id="langCode">%s</span>'
      '<svg class="lang-caret" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
      '</button><ul class="lang-menu" id="langMenu" role="listbox" aria-label="Language">%s</ul></div>'
      % (m["flag"], m["code"], "".join(items)))

def hreflang_block(slug):
    out = []
    for L in LANGS:
        out.append('  <link rel="alternate" hreflang="%s" href="%s" />' % (LANG_META[L]["hl"], canon(L, slug)))
    out.append('  <link rel="alternate" hreflang="x-default" href="%s" />' % canon("en", slug))
    return "\n".join(out)

TOKEN_RE = re.compile(r"\{\{t:([A-Za-z0-9_]+)\}\}")

import seo_i18n as SEO

def render(lang, slug, *, title, desc, keywords, ogtype, ogimage, ogalt, jsonld, content):
    if slug in SEO.PAGES.get(lang, {}):
        jt, jd, jk = SEO.PAGES[lang][slug]
        title = jt; desc = jd or desc; keywords = jk or keywords
    doc = HEAD + HEADER + content + FOOTER
    repl = {
        "{{LANG}}": LANG_META[lang]["hl"],
        "{{TITLE}}": esc(title),
        "{{DESC}}": esc(desc),
        "{{KEYWORDS}}": esc(keywords),
        "{{CANONICAL}}": canon(lang, slug),
        "{{HREFLANG}}": hreflang_block(slug),
        "{{OGTYPE}}": ogtype,
        "{{OGTITLE}}": esc(title),
        "{{OGIMAGE}}": ogimage,
        "{{OGALT}}": esc(ogalt),
        "{{OGLOCALE}}": LANG_META[lang]["locale"],
        "{{JSONLD}}": jsonld,
        "{{ROOT}}": page_url(lang, ""),
        "{{GADGETBTN}}": gadget_btn(),
        "{{GADGETMENU}}": gadget_menu(),
        "{{GADGETFOOT}}": gadget_footer(),
        "{{LANGSWITCH}}": lang_switch(lang, slug),
        "{{SHOPCFG}}": shop_cfg(lang),
        "{{LEGAL}}": legal_footer(lang),
        "{{CARTBTN}}": cart_button() if cart_live() else "",
        "{{CART}}": cart_drawer(lang) if cart_live() else "",
    }
    for k, v in repl.items():
        doc = doc.replace(k, v)
    doc = doc.replace("{{ROOT}}", page_url(lang, ""))   # also inside the cart drawer inserted above
    doc = TOKEN_RE.sub(lambda mm: t(lang, mm.group(1)), doc)
    return doc

def write_page(lang, slug, doc):
    rel = page_url(lang, slug).strip("/")
    d = os.path.join(OUT, rel) if rel else OUT
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)

# =======================================================================
# JSON-LD
# =======================================================================
def jsonld_script(obj):
    return '  <script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n  </script>"

def breadcrumb_ld(lang, trail):
    items = []
    for i, (name, slug) in enumerate(trail, 1):
        items.append({"@type":"ListItem","position":i,"name":name,"item":canon(lang,slug)})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

# =======================================================================
# CONTENT BUILDERS
# =======================================================================
# per-row prices for multi-variant products on cards: (label, old, new)
CARD_PRICE_ROWS = {
    "bumpers": [("Front", "€1,000", "€900"), ("Rear", "€900", "€810")],
}

# "only front / only rear" sub-prices for the fender kits: (key, old, new)
SPLIT_PRICES = {
    "wrc":    [("front", "€3,960", "€3,564"), ("rear", "€5,940", "€5,346")],
    "kit22b": [("front", "€3,560", "€3,204"), ("rear", "€5,340", "€4,806")],
}

def split_html(kid, cls="card-split"):
    rows = SPLIT_PRICES.get(kid)
    if not rows:
        return ""
    return ('<span class="%s">' % cls) + "".join(
        '<span class="cs-row"><span class="cs-l">{{t:only%s}}</span><span class="cs-o">%s</span><span class="cs-n">%s</span></span>'
        % ("Front" if k == "front" else "Rear", esc(o), esc(n)) for k, o, n in rows) + '</span>'

def card_price_html(kid):
    if kid in SPLIT_PRICES:
        return ('<span class="card-price card-price-split"><span class="cps-main"><span class="po">%s</span> <span class="pn">%s</span></span>%s</span>'
                % (esc(PRICES[kid]), esc(PRICES_NEW[kid]), split_html(kid)))
    rows = CARD_PRICE_ROWS.get(kid)
    if kid not in SALE_KIDS:
        return '<span class="card-price"><span class="pn reg">%s</span></span>' % esc(PRICES_NEW[kid])
    if not rows:
        return ('<span class="card-price"><span class="po">%s</span> <span class="pn">%s</span></span>'
                % (esc(PRICES[kid]), esc(PRICES_NEW[kid])))
    return ('<span class="card-price card-price-rows">' + "".join(
        '<span class="cpr"><span class="cpl">%s</span><span class="po">%s</span><span class="pn">%s</span></span>'
        % (esc(l), esc(o), esc(n)) for l, o, n in rows) + '</span>')

def product_card(kid, lang):
    k = KITS[kid]
    n = len(k["images"])
    word = t(lang,"photosWord") if n != 1 else t(lang,"photoWord")
    return (
      '<a class="product-card reveal tilt" href="{{ROOT}}%s/" aria-label="%s">'
      '<div class="card-media"><img loading="lazy" decoding="async" src="%s" srcset="%s 400w, %s 800w" sizes="(max-width: 560px) 92vw, (max-width: 1024px) 46vw, 360px" width="800" height="550" alt="%s" />'
      '<span class="card-badge">{{t:galleryWord}} · %d %s</span></div>'
      '<div class="card-body"><span class="card-index">%02d</span><h3>%s</h3>'
      '<p>{{t:%s}}</p>'
      '[[SALETAG]]'
      '<div class="card-foot">[[CARDPRICE]]'
      '[[CARDBUY]]'
      '<span class="card-cta">{{t:viewProduct}} <span aria-hidden="true">&rarr;</span></span></div>'
      '</div></a>'
      % (k["slug"], esc(k["title"]), web(k["card"], "800"), web(k["card"], "400"), web(k["card"], "800"),
         esc(k["title"]), n, word, k["order"], esc(k["title"]), k["blurb"],
         )).replace('[[SALETAG]]', ('<span class="card-tag">%s</span>' % SALE_TAG) if kid in SALE_KIDS else '<span class="card-tag is-new">{{t:newTag}}</span>').replace('[[CARDPRICE]]', card_price_html(kid)).replace('[[CARDBUY]]', card_buy_html(kid))

def card_buy_html(kid):
    k = KITS[kid]
    if cart_live():
        opts = OI.OPTIONS[kid]
        if len(opts) == 1:
            return ('<span class="card-buy" role="button" tabindex="0" data-cart-key="%s:%s">{{t:addToCart}}</span>'
                    % (kid, opts[0][0]))
        return ('<span class="card-buy" role="link" tabindex="0" data-buy-href="{{ROOT}}%s/#add">{{t:addToCart}}</span>' % k["slug"])
    if pay_live():
        return '<span class="card-buy" role="link" tabindex="0" data-buy-href="{{ROOT}}%s/#buy">{{t:buyNow}}</span>' % k["slug"]
    return ''

def soon_card(lang):
    return (
      '<article class="product-card reveal is-soon">'
      '<div class="card-media soon-media"><span class="soon-text">{{t:soonBig}}</span>'
      '<div class="soon-loader" aria-hidden="true"><span class="soon-loading-label">Loading</span>'
      '<span class="soon-loader-track"><span class="soon-loader-fill"></span></span></div>'
      '<span class="soon-jp" aria-hidden="true">近日公開</span></div>'
      '<div class="card-body"><span class="card-index">06</span><h3>WRC Dashboard Panel</h3>'
      '<span class="card-cta soon">{{t:inDev}}</span></div></article>')

def why_grid():
    cards = [
      ("1.jpg","whyT1","whyD1",'<path d="M12 2l8 4v6c0 5-3.4 8.3-8 10-4.6-1.7-8-5-8-10V6l8-4z"/><path d="M9 12l2 2 4-4"/>'),
      ("2.jpeg","whyT2","whyD2",'<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/>'),
      ("3.jpg","whyT3","whyD3",'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>'),
      ("4.jpg","whyT4","whyD4",'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.9 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.9-3.8-9S9.5 5.7 12 3z"/>'),
    ]
    out = ['<div class="why-grid">']
    for bg,tk,dk,svg in cards:
        out.append(
          '<article class="why-card reveal has-bg" data-bg="%s">'
          '<div class="why-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">%s</svg></div>'
          '<h3>{{t:%s}}</h3><p>{{t:%s}}</p></article>' % (web(bg, "800"),svg,tk,dk))
    out.append('</div>')
    return "".join(out)

def about_section():
    return '''
    <section class="about section" id="about">
      <span class="section-index" aria-hidden="true">02 · 会社</span>
      <div class="container about-grid">
        <div class="about-media reveal tilt">
          <div class="about-gallery" id="aboutGallery" aria-label="Subaru 22B build gallery"></div>
          <div class="about-badge"><span class="badge-num">0.8<small>mm</small></span><span class="badge-label">Zincore galvanized steel</span></div>
          <span class="hinomaru" aria-hidden="true"></span>
        </div>
        <div class="about-copy">
          <p class="eyebrow reveal"><span class="tick"></span><span>{{t:aboutEyebrow}}</span></p>
          <h2 class="section-title reveal">{{t:aboutTitle}}</h2>
          <p class="reveal">{{t:aboutP1}}</p>
          <p class="reveal">{{t:aboutP2}}</p>
          <ul class="about-stats reveal">
            <li><strong data-count="2">0</strong><span>{{t:statPlatforms}}</span></li>
            <li><strong data-count="100" data-suffix="%">0</strong><span>{{t:statSteel}}</span></li>
            <li><strong data-count="0" data-text="Asia">Asia</strong><span>{{t:statDist}}</span></li>
          </ul>
        </div>
      </div>
    </section>'''

def gallery_section():
    return '''
    <section class="gallery section" id="gallery">
      <span class="section-index" aria-hidden="true">05 · 写真</span>
      <div class="container"><div class="section-head">
        <p class="eyebrow reveal"><span class="tick"></span><span>{{t:galleryEyebrow}}</span></p>
        <h2 class="section-title reveal">{{t:galleryTitle}}</h2>
        <p class="section-lead reveal">{{t:galleryLead}}</p>
      </div></div>
      <div class="container"><div class="slideshow reveal" id="slideshow" aria-roledescription="carousel" aria-label="Steel builds slideshow">
        <div class="slide-track" id="slideTrack"></div>
        <div class="slide-vignette" aria-hidden="true"></div>
        <span class="corner-mark tl small" aria-hidden="true"></span>
        <span class="corner-mark br small" aria-hidden="true"></span>
        <div class="slide-caption"><span class="sc-index" id="slideCount">01 / 08</span><span class="sc-text" id="slideText"></span></div>
        <button class="slide-nav prev" id="slidePrev" aria-label="Previous slide">&lsaquo;</button>
        <button class="slide-nav next" id="slideNext" aria-label="Next slide">&rsaquo;</button>
        <div class="slide-dots" id="slideDots"></div>
        <div class="slide-progress" id="slideProgress"><span></span></div>
      </div></div>
    </section>'''

def contact_section(with_video=True):
    vid = '''
      <div class="section-video" id="bgVideos" aria-hidden="true">
        <video class="bgv active" data-i="0" muted playsinline preload="none" data-poster="/KARSUKI/karsuki-poster.jpg"><source src="/assets/video/contact-1.mp4" type="video/mp4" /></video>
        <video class="bgv" data-i="1" muted playsinline preload="none"><source src="/assets/video/contact-2.mp4" type="video/mp4" /></video>
        <div class="section-video-tint"></div>
      </div>''' if with_video else ''
    return '''
    <section class="contact section" id="contact">''' + vid + '''
      <span class="section-index" aria-hidden="true">06 · 連絡</span>
      <div class="container contact-grid">
        <div class="contact-copy">
          <p class="eyebrow reveal"><span class="tick"></span><span>{{t:contactEyebrow}}</span></p>
          <h2 class="section-title reveal">{{t:contactTitle}}</h2>
          <p class="reveal">{{t:contactP}}</p>
          <ul class="contact-list reveal">
            <li><span class="c-label">{{t:labelEmail}}</span><a href="mailto:info@karsuki.com">info@karsuki.com</a></li>
            <li><span class="c-label">WhatsApp</span><a href="https://wa.me/66843701699" target="_blank" rel="noopener">+66 84 370 1699</a></li>
            <li><span class="c-label">Instagram</span><a href="https://instagram.com/karsukiworks" target="_blank" rel="noopener">@karsukiworks</a></li>
            <li><span class="c-label">{{t:labelLocation}}</span><span>Asia</span></li>
          </ul>
          <a href="mailto:info@karsuki.com" class="btn btn-primary btn-lg reveal magnetic">{{t:contactKarsuki}}</a>
        </div>
        <aside class="contact-panel reveal" aria-label="Distribution highlights">
          <span class="hinomaru small" aria-hidden="true"></span>
          <h3>{{t:panelTitle}}</h3>
          <p>{{t:panelText}}</p>
          <div class="panel-rows">
            <div><span>{{t:rowPlatforms}}</span><strong>22B · WRC</strong></div>
            <div><span>{{t:rowMaterial}}</span><strong>0.8mm steel</strong></div>
            <div><span>{{t:rowFitment}}</span><strong>Scan-accurate</strong></div>
            <div><span>{{t:rowShipping}}</span><strong>{{t:worldwide}}</strong></div>
          </div>
        </aside>
      </div>
    </section>'''

def products_grid(lang):
    cards = "".join(product_card(k, lang) for k in PRODUCT_ORDER)
    return '<div class="card-grid">' + cards + '</div>'

# ---- HOME ----
def news_strip():
    return ('<section class="news-strip"><div class="container news-grid">'
      '<div class="news-card reveal"><span class="news-badge">{{t:newBadge}}</span>'
      '<h3>{{t:payNewTitle}}</h3><p>{{t:payNewText}}</p>' + PAY_BADGES + '</div>'
      + (('<a class="news-card news-card-link reveal" href="%s" target="_blank" rel="noopener">'
          '<span class="news-badge">{{t:shopOpenBadge}}</span>'
          '<h3>{{t:shopOpenTitle}}</h3><p>{{t:shopOpenText}}</p>'
          '<span class="news-cta">{{t:shopCta}} <span aria-hidden="true">&rarr;</span></span></a>' % CI.SHOP_URL) if CI.GADGET_SHOP_READY else
      ('<div class="news-card reveal is-soon"><span class="news-badge soon">{{t:soonBadge}}</span>'
      '<h3>{{t:shopTitle}}</h3><p>{{t:shopText}}</p>'
      '<span class="news-loader" aria-hidden="true"><span class="soon-loader-track"><span class="soon-loader-fill"></span></span></span></div>')) +
      '</div></section>')

def build_home(lang):
    hero = '''
    <section class="hero hero-r" id="hero">
      <script>document.documentElement.classList.add("js");</script>
      <div class="hr-media" data-after="/assets/hero/after{m}.{x}?v=1" data-map="/assets/hero/map.webp?v=1" data-alt-after="{{t:hrAltAfter}}">
        <picture class="hr-poster">
          <source media="(max-width: 880px)" type="image/webp" srcset="/assets/hero/before-m.webp?v=1" />
          <source media="(max-width: 880px)" srcset="/assets/hero/before-m.jpg?v=1" />
          <source type="image/webp" srcset="/assets/hero/before.webp?v=1" />
          <img src="/assets/hero/before.jpg?v=1" width="1792" height="1008" alt="{{t:hrAltBefore}}" fetchpriority="high" />
        </picture>
        <div class="hr-divider" role="slider" tabindex="0" aria-label="{{t:hrBefore}} / {{t:hrAfter}}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="70"><span aria-hidden="true">&#8596;</span></div>
      </div>
      <div class="hr-shade" aria-hidden="true"></div>
      <span class="corner-mark tl" aria-hidden="true"></span>
      <span class="corner-mark tr" aria-hidden="true"></span>
      <div class="container hr-content">
        <div class="hr-stages">
          <div class="hr-stage" data-stage="0">
            <p class="eyebrow"><span class="tick"></span><span>{{t:hrBefore}}</span></p>
            <p class="hr-line">{{t:hrS1}}</p>
          </div>
          <div class="hr-stage" data-stage="1">
            <p class="hr-line">{{t:hrS2}}</p>
            <p class="hr-spec">{{t:hrS2spec}}</p>
          </div>
          <div class="hr-stage" data-stage="2">
            <p class="eyebrow"><span class="tick"></span><span>{{t:heroEyebrow}}</span></p>
            <h1 class="hr-line">{{t:heroTitle}}</h1>
          </div>
        </div>
        <div class="hero-actions">
          <a href="{{ROOT}}products/" class="btn btn-primary magnetic">{{t:exploreProducts}}</a>
          <a href="{{ROOT}}contact/" class="btn btn-ghost magnetic">{{t:contactUs}}</a>
        </div>
      </div>
      <div class="hr-foot container">
        <p class="hr-cue" aria-hidden="true"><span>&larr;</span> <span class="hr-cue-m">{{t:hrMove}}</span><span class="hr-cue-t">{{t:hrDrag}}</span> <span>&rarr;</span></p>
        <div class="hr-bar" role="slider" tabindex="0" aria-label="{{t:hrBefore}} / {{t:hrAfter}}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
          <span class="hr-bl">{{t:hrBefore}}</span><span class="hr-track" aria-hidden="true"><i></i><b></b></span><span class="hr-bl">{{t:hrAfter}}</span>
        </div>
      </div>
      <div class="hero-marquee" aria-hidden="true"><div class="marquee-track">
        <span>SUBARU 22B COUPE</span><span class="sep">&#10005;</span><span>IMPREZA WRC</span><span class="sep">&#10005;</span><span>ZETON GARAGE</span><span class="sep">&#10005;</span><span>0.8MM ZINCORE STEEL</span><span class="sep">&#10005;</span>
        <span>SUBARU 22B COUPE</span><span class="sep">&#10005;</span><span>IMPREZA WRC</span><span class="sep">&#10005;</span><span>ZETON GARAGE</span><span class="sep">&#10005;</span><span>0.8MM ZINCORE STEEL</span><span class="sep">&#10005;</span>
      </div></div>
      <script src="/assets/hero-restore.js?v=1" defer></script>
    </section>'''
    products = '''
    <section class="products section" id="products">
      <span class="section-index" aria-hidden="true">03 · 製品</span>
      <div class="container"><div class="section-head">
        <p class="eyebrow reveal"><span class="tick"></span><span>{{t:prodEyebrow}}</span></p>
        <h2 class="section-title reveal">{{t:prodTitle}}</h2>
        <p class="section-lead reveal">{{t:prodLead}}</p>
      </div>''' + products_grid(lang) + '</div></section>'
    why = '''
    <section class="why section" id="why">
      <span class="section-index" aria-hidden="true">04 · 理由</span>
      <div class="container"><div class="section-head">
        <p class="eyebrow reveal"><span class="tick"></span><span>{{t:whyEyebrow}}</span></p>
        <h2 class="section-title reveal">{{t:whyTitle}}</h2>
      </div>''' + why_grid() + '</div></section>'
    bf = ('<section class="bf-banner" aria-label="New Year sale">'
          '<div class="container bf-inner">'
          '<span class="bf-kicker">Limited time offer</span>'
          '<h2 class="bf-title">New Year <span class="pct">Sale</span></h2>'
          '<p class="bf-sub"><span class="bf-off">&#8722;10%</span> off every steel body kit</p>'
          '<a href="{{ROOT}}products/" class="btn btn-primary btn-lg magnetic">Shop the sale</a>'
          '</div></section>')
    content = hero + bf + news_strip() + about_section() + products + why + gallery_section() + contact_section(True)

    ld = [
        {"@context":"https://schema.org","@type":"Organization","name":"KARSUKI","alternateName":"KARSUKI Works",
         "url":DOMAIN+"/","logo":DOMAIN+"/KARSUKI/karsuki-logo.png","description":t(lang,"footerTagline"),
         "brand":{"@type":"Brand","name":"Zeton Garage"},
         "areaServed":["JP","TH","SG","MY","HK","TW","KR","CN","VN","PH","ID","AU","NZ","US","GB","DE","PL"],
         "address":{"@type":"PostalAddress","streetAddress":"Mszczonowska 35","postalCode":"05-555","addressLocality":"Tarczyn","addressCountry":"PL"},
         "contactPoint":{"@type":"ContactPoint","contactType":"sales","email":"info@karsuki.com","availableLanguage":["en","ja","zh","ko","th","vi","pl"]},
         "sameAs":["https://www.instagram.com/karsukiworks/"] + ([CI.SHOP_URL + "/"] if CI.GADGET_SHOP_READY else [])},
        {"@context":"https://schema.org","@type":"WebSite","name":"KARSUKI","url":DOMAIN+"/","inLanguage":LANG_META[lang]["hl"]},
    ]
    jsonld = "\n".join(jsonld_script(o) for o in ld)
    title = "KARSUKI, Premium Steel Body Kit for Subaru Icons | Official Distributor for Asia"
    return render(lang, "", title=title, desc=t(lang,"heroSub"),
        keywords="Subaru 22B, Subaru WRC, Impreza, steel body kit, steel body panels, Zeton Garage, front fenders, rear quarter panels, restoration, Asia distributor, KARSUKI",
        ogtype="website", ogimage=OG_DEFAULT, ogalt="KARSUKI — Subaru with premium steel body kit",
        jsonld=jsonld, content=content)

def eur(v):
    return "\u20ac{:,.0f}".format(v)

def transfer_price_html(kid):
    d = OI.TRANSFER_DISCOUNT
    if not d:
        return ""
    opts = OI.OPTIONS[kid]
    f = (100 - d) / 100.0
    rnd = lambda x: int(x * f + 0.5)
    if len(opts) == 1:
        val = eur(rnd(opts[0][1]))
    else:
        if opts[0][0] == "kit":
            val = eur(rnd(opts[0][1]))
        else:
            val = " · ".join("%s %s" % ("Front" if o[0] == "front" else "Rear", eur(rnd(o[1])))
                             for o in opts if o[0] in ("front", "rear"))
    return ('<p class="pp-transfer reveal"><span class="ptr-v">%s</span> {{t:transferWord}} '
            '<span class="ptr-tag">&#8722;%d%%</span></p>' % (val, d))

def order_section(lang, kid):
    k = KITS[kid]
    opts = OI.OPTIONS[kid]
    o_html = []
    for key, price, labels in opts:
        lab = labels.get(lang) or labels.get("en") or k["title"]
        val = "%s %s" % (labels.get("en") or k["title"], eur(price))
        o_html.append('<option value="%s">%s — %s</option>' % (esc(val), esc(lab), eur(price)))
    d = OI.TRANSFER_DISCOUNT
    disc = (' <em>&#8722;%d%%</em>' % d) if d else ''
    pay_val = "Bank transfer (-%d%%)" % d if d else "Bank transfer"
    return (
      '<section class="section order-sec" id="order"><div class="container">'
      '<div class="order-card reveal">'
      '<div class="order-head"><p class="eyebrow"><span class="tick"></span><span>{{t:orderTitle}}</span></p>'
      '<h2 class="section-title">%s</h2><p class="order-lead">{{t:orderLead}}</p>'
      '<p class="order-lead small"><span class="dot"></span>{{t:leadTime}}</p></div>'
      '<form class="order-form" data-order-form data-key="%s" data-to="%s" novalidate>'
      '<input type="hidden" name="Product" value="%s" />'
      '<input type="hidden" name="Language" value="%s" />'
      '<input type="hidden" name="Page" value="%s" />'
      '<input type="checkbox" name="botcheck" class="of-hp" tabindex="-1" autocomplete="off" aria-hidden="true" />'
      '<div class="of-grid">'
      '<label class="of-f of-wide"><span>{{t:fVariant}}</span><select name="Option" required>%s</select></label>'
      '<label class="of-f"><span>{{t:fQty}}</span><input type="number" name="Quantity" min="1" max="20" value="1" required /></label>'
      '<fieldset class="of-f of-wide of-radios"><legend>{{t:fBuyer}}</legend>'
      '<label><input type="radio" name="Buyer" value="Private person" checked /> {{t:fPrivate}}</label>'
      '<label><input type="radio" name="Buyer" value="Company" /> {{t:fCompany}}</label></fieldset>'
      '<label class="of-f of-co" hidden><span>{{t:fCompanyName}} *</span><input name="Company" autocomplete="organization" /></label>'
      '<label class="of-f of-co" hidden><span>{{t:fVat}}</span><input name="VAT ID" /></label>'
      '<label class="of-f"><span>{{t:fName}} *</span><input name="Name" required autocomplete="name" /></label>'
      '<label class="of-f"><span>{{t:fEmail}} *</span><input type="email" name="email" required autocomplete="email" /></label>'
      '<label class="of-f"><span>{{t:fPhone}} *</span><input type="tel" name="Phone" required autocomplete="tel" /></label>'
      '<label class="of-f"><span>{{t:fCountry}} *</span><input name="Country" required autocomplete="country-name" /></label>'
      '<label class="of-f of-wide"><span>{{t:fStreet}} *</span><input name="Street" required autocomplete="street-address" /></label>'
      '<label class="of-f"><span>{{t:fZip}} *</span><input name="Postal code" required autocomplete="postal-code" /></label>'
      '<label class="of-f"><span>{{t:fCity}} *</span><input name="City" required autocomplete="address-level2" /></label>'
      '<fieldset class="of-f of-wide of-radios"><legend>{{t:fPay}}</legend>'
      '<label><input type="radio" name="Payment" value="%s" checked /> {{t:payTransfer}}%s</label>'
      '<label><input type="radio" name="Payment" value="Card / Apple Pay / Google Pay (Stripe)" /> {{t:payCard}}</label>'
      '<label><input type="radio" name="Payment" value="PayPal" /> {{t:payPaypal}}</label></fieldset>'
      '<label class="of-f of-wide"><span>{{t:fNotes}}</span><textarea name="Notes" rows="3"></textarea></label>'
      '<label class="of-consent of-wide"><input type="checkbox" name="Consent" value="yes" required /> <span>{{t:fConsent}}</span></label>'
      '</div>'
      '<div class="of-actions"><button type="submit" class="btn btn-primary" data-sending="{{t:fSending}}">{{t:fSubmit}}</button>'
      '<p class="of-msg" role="status" aria-live="polite" data-ok="{{t:fOk}}" data-mail="{{t:fMail}}" data-err="{{t:fErr}}"></p></div>'
      '</form></div></div></section>'
      % (esc(k["title"]), esc(OI.WEB3FORMS_KEY), esc(OI.ORDER_EMAIL), esc(k["title"]), lang, canon(lang, k["slug"]),
         "".join(o_html), esc(pay_val), disc))

import legal_pages as LP

try:
    STRIPE = json.load(open(os.path.join(HERE, "stripe_ids.json"), encoding="utf-8"))
except Exception:
    STRIPE = {"links": {}}

def pay_live():
    return bool(STRIPE.get("links"))

def legal_footer(lang):
    c = OI.COMPANY
    if not c.get("name"):
        return ""
    bits = [esc(c["name"])]
    if c.get("address"): bits.append(esc(c["address"]))
    if c.get("nip"): bits.append("NIP " + esc(c["nip"]))
    links = " · ".join('<a href="%s">%s</a>' % (page_url(lang, s), t(lang, s)) for s in ("terms", "returns", "privacy"))
    return '<p class="footer-fine footer-legal">%s<br />%s</p>' % (" · ".join(bits), links)

PAY_BADGES = ('<div class="pay-badges" aria-label="Payment methods">'
  '<span class="pb pb-visa">VISA</span><span class="pb pb-mc"><i></i><i></i></span>'
  '<span class="pb pb-apple">&#63743; Pay</span><span class="pb pb-g">G Pay</span>'
  '<span class="pb pb-pp">PayPal</span>'
  '<span class="pb-secure"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>{{t:securePay}}</span></div>')

def product_actions(lang, kid):
    if cart_live():
        opts = OI.OPTIONS[kid]
        k = KITS[kid]
        if len(opts) == 1:
            sel = ''
            add = '<button type="button" class="btn btn-primary magnetic" data-cart-add data-cart-key="%s:%s">%s{{t:addToCart}}</button>' % (kid, opts[0][0], BAG_SVG)
        else:
            sel = ('<label class="cart-opt"><span class="sr-only">{{t:fVariant}}</span><select data-cart-opt>%s</select></label>'
                   % "".join('<option value="%s:%s">%s — %s</option>' % (kid, key, esc(labels.get(lang) or labels.get("en") or k["title"]), eur(price))
                             for key, price, labels in opts))
            add = '<button type="button" class="btn btn-primary magnetic" data-cart-add>%s{{t:addToCart}}</button>' % BAG_SVG
        return ('<div class="pp-actions pp-cart reveal" id="add" data-cart-wrap>' + sel + add +
                '<button type="button" class="btn btn-ghost" data-buy-open>{{t:buyNow}}</button>'
                '<a href="#order" class="btn btn-ghost">{{t:payTransferBtn}}</a></div>' + PAY_BADGES)
    if pay_live():
        return ('<div class="pp-actions reveal"><button type="button" class="btn btn-primary magnetic" data-buy-open>{{t:buyNow}}</button>'
                '<a href="#order" class="btn btn-ghost">{{t:payTransferBtn}}</a></div>' + PAY_BADGES)
    return ('<div class="pp-actions reveal"><a href="#order" class="btn btn-primary magnetic">{{t:orderNow}}</a>'
            '<a href="{{ROOT}}contact/" class="btn btn-ghost">{{t:enquireKit}}</a></div>')

BAG_SVG = ('<svg class="bag-ico" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
           '<path d="M5 8h14l-1.2 12.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>')

def cart_live():
    return bool(CI.CART_WORKER_URL) and pay_live()

def cart_button():
    return ('<button type="button" class="cart-btn" data-cart-open aria-label="{{t:cartTitle}}">' + BAG_SVG +
            '<span class="cart-count" data-cart-count hidden>0</span></button>')

def cart_items(lang):
    items = {}
    for kid in PRODUCT_ORDER:
        k = KITS[kid]
        opts = OI.OPTIONS[kid]
        for key, price, labels in opts:
            nm = k["title"] if len(opts) == 1 else "%s — %s" % (k["title"], labels.get(lang) or labels.get("en"))
            items["%s:%s" % (kid, key)] = {"n": nm, "p": price, "kg": OI.WEIGHTS["%s:%s" % (kid, key)],
                                           "img": web(k["card"], "400"), "url": page_url(lang, k["slug"])}
    return items

def cart_drawer(lang):
    cfg = {"lang": lang, "worker": CI.CART_WORKER_URL, "items": cart_items(lang),
           "zones": OI.ZONES, "rates": OI.RATES, "tiers": OI.TIERS,
           "bulky": OI.BULKY, "surcharge": OI.SURCHARGE_PCT,
           "msg": {"err": t(lang, "cartErr"), "heavy": t(lang, "cartTooHeavy"), "choose": t(lang, "cartChoose"),
                   "remove": t(lang, "cartRemove"), "added": t(lang, "addedToCart")}}
    return (
      '<div class="cart-ov" data-cart-ov hidden></div>'
      '<aside class="cart-drawer" id="cart" aria-hidden="true" aria-labelledby="cart-title" role="dialog">'
      '<div class="cart-head"><h2 id="cart-title">' + BAG_SVG + '{{t:cartTitle}}</h2>'
      '<button type="button" class="buy-x" data-cart-close aria-label="{{t:close}}">&times;</button></div>'
      '<div class="cart-body"><ul class="cart-list" data-cart-list></ul>'
      '<div class="cart-empty" data-cart-empty><p>{{t:cartEmpty}}</p>'
      '<a class="btn btn-ghost btn-sm" href="{{ROOT}}products/">{{t:cartContinue}}</a></div></div>'
      '<div class="cart-foot" data-cart-foot>'
      '<label class="of-f"><span>{{t:fCountryShip}}</span><select data-cart-country><option value="">{{t:selectCountry}}</option></select></label>'
      '<dl class="buy-sum"><div><dt>{{t:sumProducts}}</dt><dd data-cart-sum="products">—</dd></div>'
      '<div><dt>{{t:sumShipping}}</dt><dd data-cart-sum="shipping">—</dd></div>'
      '<div class="tot"><dt>{{t:sumTotal}}</dt><dd data-cart-sum="total">—</dd></div></dl>'
      '<p class="cart-note">{{t:cartShipNote}} {{t:leadTime}}</p>'
      '<p class="buy-msg" data-cart-msg role="status" aria-live="polite"></p>'
      '<button type="button" class="btn btn-primary buy-pay" data-cart-pay disabled>'
      '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg> {{t:cartPay}}</button>'
      + PAY_BADGES +
      '<p class="buy-note">{{t:redirectNote}} <a href="%s">{{t:terms}}</a> · <a href="%s">{{t:returns}}</a></p>'
      '<p class="buy-note"><a href="{{ROOT}}contact/">{{t:cartTransfer}}</a></p>'
      '</div></aside>'
      '<div class="cart-toast" data-cart-toast role="status" aria-live="polite"></div>'
      '<script>window.KARSUKI_CART = %s;</script>'
      '<script src="/assets/cart.js?v=2" defer></script>'
      % (page_url(lang, "terms"), page_url(lang, "returns"), json.dumps(cfg, ensure_ascii=False)))

def tier_of(kg):
    for i, lim in enumerate(OI.TIERS):
        if kg <= lim:
            return i
    return -1

def ship_cost(zone, lines):
    """lines: [(item_key, qty)] -> EUR shipping or None (too heavy). Same rule in cart.js, pay.js, worker."""
    total = sum(OI.WEIGHTS[k] * q for k, q in lines)
    bulky = sum(OI.WEIGHTS[k] * q for k, q in lines if k in OI.BULKY)
    t = tier_of(total)
    if t < 0:
        return None
    s = OI.RATES[zone][t]
    if bulky > 0:
        s += int(OI.RATES[zone][tier_of(bulky)] * OI.SURCHARGE_PCT / 100.0 / 5 + 0.5) * 5
    return s

def build_cart_worker():
    prices = STRIPE.get("prices", {})
    items = {}
    for kid in PRODUCT_ORDER:
        for key, price, labels in OI.OPTIONS[kid]:
            ck = "%s:%s" % (kid, key)
            if ck not in prices:
                raise SystemExit("Missing Stripe price for " + ck)
            nm = KITS[kid]["title"] if len(OI.OPTIONS[kid]) == 1 else "%s — %s" % (KITS[kid]["title"], labels.get("en"))
            items[ck] = {"name": nm, "price": price, "kg": OI.WEIGHTS[ck], "stripePrice": prices[ck]}
    shop = {"v": 1, "items": items, "zones": OI.ZONES, "rates": OI.RATES, "tiers": OI.TIERS,
            "bulky": OI.BULKY, "surcharge": OI.SURCHARGE_PCT}
    with open(os.path.join(OUT, "assets", "shop-data.json"), "w", encoding="utf-8") as f:
        json.dump(shop, f, ensure_ascii=False, indent=1)
    data = {"site": DOMAIN, "origins": [DOMAIN, DOMAIN.replace("://www.", "://")], "langs": LANGS,
            "dataUrl": DOMAIN + "/assets/shop-data.json",
            "lead": {L: t(L, "leadTime") for L in LANGS}, "shipName": "Crated freight from Poland",
            "thanks": {L: page_url(L, "order-confirmed") for L in LANGS},
            "home": {L: page_url(L, "") for L in LANGS},
            "termsText": "By paying you accept the KARSUKI Terms of Sale and Returns policy: www.karsuki.com/terms/ and www.karsuki.com/returns/"}
    tpl = open(os.path.join(HERE, "cart_worker_template.js"), encoding="utf-8").read()
    out = os.path.join(HERE, "..", "KARSUKI-cart-worker.js")
    with open(out, "w", encoding="utf-8") as f:
        f.write(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, indent=1)))

def all_countries():
    out = []
    for z in OI.ZONES.values():
        out += z
    return out

def buy_dialog(lang, kid):
    k = KITS[kid]
    opts = "".join('<option value="%s" data-price="%d">%s — %s</option>'
                   % (key, price, esc(labels.get(lang) or labels.get("en") or k["title"]), eur(price))
                   for key, price, labels in OI.OPTIONS[kid])
    keys = [o[0] for o in OI.OPTIONS[kid]]
    cfg = {"lang": lang, "zones": OI.ZONES, "rates": OI.RATES, "tiers": OI.TIERS,
           "weights": {key: OI.WEIGHTS["%s:%s" % (kid, key)] for key in keys},
           "links": {key: {z: STRIPE["links"].get("%s:%s|%s" % (kid, key, z)) for z in OI.ZONES} for key in keys},
           "kid": kid, "worker": CI.CART_WORKER_URL if cart_live() else "",
           "bulky": [key for key in keys if "%s:%s" % (kid, key) in OI.BULKY], "surcharge": OI.SURCHARGE_PCT,
           "msgErr": t(lang, "cartErr")}
    return (
      '<dialog id="buy-dialog" class="buy-dialog" aria-labelledby="buy-title">'
      '<form method="dialog" novalidate>'
      '<button type="button" class="buy-x" data-buy-close aria-label="{{t:close}}">&times;</button>'
      '<p class="eyebrow"><span class="tick"></span><span>{{t:buyTitle}}</span></p>'
      '<h2 id="buy-title" class="buy-h">%s</h2>'
      '<div class="of-grid">'
      '<label class="of-f of-wide"><span>{{t:fVariant}}</span><select name="option">%s</select></label>'
      '<label class="of-f of-wide"><span>{{t:fCountryShip}}</span><select name="country" required><option value="">{{t:selectCountry}}</option></select></label>'
      '</div>'
      '<dl class="buy-sum"><div><dt>%s</dt><dd data-sum="product">—</dd></div>'
      '<div><dt>{{t:sumShipping}}</dt><dd data-sum="shipping">—</dd></div>'
      '<div class="tot"><dt>{{t:sumTotal}}</dt><dd data-sum="total">—</dd></div></dl>'
      '<p class="buy-lead"><span class="dot"></span>{{t:leadTime}}</p>'
      '<p class="buy-msg" role="status" aria-live="polite"></p>'
      '<button type="submit" class="btn btn-primary buy-pay" data-pay disabled>'
      '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg> {{t:payBtn}}</button>'
      '[[BADGES]]'
      '<p class="buy-note">{{t:redirectNote}} <a href="%s" target="_blank">{{t:terms}}</a> · <a href="%s" target="_blank">{{t:returns}}</a></p>'
      '</form></dialog>'
      '<script>window.KARSUKI_PAY = %s;</script>'
      % (esc(k["title"]), opts, esc(k["title"]), page_url(lang, "terms"), page_url(lang, "returns"),
         json.dumps(cfg, ensure_ascii=False))).replace('[[BADGES]]', PAY_BADGES)

def build_thanks(lang):
    content = ('<section class="section subpage thanks-page"><div class="container" style="text-align:center;max-width:720px">'
               '<div class="ty-check" aria-hidden="true"><svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>'
               '<h1 class="section-title">{{t:tyTitle}}</h1><p class="section-lead">{{t:tyText}}</p>'
               '<p style="margin-top:28px"><a href="{{ROOT}}" class="btn btn-primary">{{t:tyHome}}</a></p>'
               '</div></section>')
    doc = render(lang, "order-confirmed", title="Order confirmed | KARSUKI", desc="Thank you for your order.",
                 keywords="KARSUKI", ogtype="website", ogimage=OG_DEFAULT, ogalt="KARSUKI",
                 jsonld="", content=content)
    head = '  <meta name="robots" content="noindex" />\n'
    if lang == "en":
        head += ('  <script>try{var l=localStorage.getItem("karsuki_lang");'
                 'if(l&&l!=="en"&&%s.indexOf(l)>=0)location.replace("/"+l+"/order-confirmed/"+location.search);}catch(e){}</script>\n'
                 % json.dumps(LANGS))
    return doc.replace("</head>", head + "</head>", 1)

def build_legal(lang, slug):
    title, fn = LP.PAGES[slug]
    doc = render(lang, slug, title="%s | KARSUKI" % title, desc="%s of KARSUKI." % title,
                 keywords="KARSUKI", ogtype="website", ogimage=OG_DEFAULT, ogalt="KARSUKI",
                 jsonld="", content=fn())
    if lang != "en":
        doc = doc.replace('<link rel="canonical" href="%s" />' % canon(lang, slug),
                          '<link rel="canonical" href="%s" />' % canon("en", slug), 1)
    return doc

def build_worker():
    prods = {}
    for kid in PRODUCT_ORDER:
        k = KITS[kid]
        opts = {}
        for key, price, labels in OI.OPTIONS[kid]:
            nm = k["title"] if len(OI.OPTIONS[kid]) == 1 else "%s — %s" % (k["title"], labels.get("en"))
            opts[key] = {"name": nm, "price": price, "kg": OI.WEIGHTS["%s:%s" % (kid, key)]}
        prods[kid] = {"image": DOMAIN + "/KARSUKI/" + k["card"], "options": opts,
                      "pages": {L: page_url(L, k["slug"]) for L in LANGS}}
    data = {"site": DOMAIN, "origins": [DOMAIN, DOMAIN.replace("://www.", "://")], "langs": LANGS,
            "products": prods, "zones": OI.ZONES, "rates": OI.RATES, "tiers": OI.TIERS,
            "lead": {L: t(L, "leadTime") for L in LANGS},
            "shipName": {L: t(L, "sumShipping") for L in LANGS},
            "thanks": {L: page_url(L, "order-confirmed") for L in LANGS},
            "termsText": "By paying you accept the KARSUKI Terms of Sale and Returns policy: www.karsuki.com/terms/ and www.karsuki.com/returns/"}
    tpl = open(os.path.join(HERE, "worker_template.js"), encoding="utf-8").read()
    os.makedirs(os.path.join(OUT, "worker"), exist_ok=True)
    with open(os.path.join(OUT, "worker", "karsuki-checkout-worker.js"), "w", encoding="utf-8") as f:
        f.write(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, indent=1)))

# ---- PRODUCT ----
def build_product(lang, kid):
    k = KITS[kid]
    slug = k["slug"]
    eyebrow = tkit(lang, kid, "eyebrow")
    desc = tkit(lang, kid, "desc")
    specs = tkit(lang, kid, "specs")
    hero_local = "/KARSUKI/" + k["hero"]
    hero_remote = img_remote(("2026/06/" if kid=="wrc" else "2025/06/") + k["hero"])

    # gallery
    thumbs = []
    for i, p in enumerate(k["images"]):
        thumbs.append(
          '<button type="button" class="pg-thumb%s" data-full="%s" data-remote="%s" aria-label="Photo %d">'
          '<img loading="lazy" decoding="async" src="%s" width="84" height="63" alt="" /></button>'
          % (" active" if i==0 else "", web(p, "l"), img_local(p), i+1, web(p, "t")))
    first = k["images"][0]
    gallery = (
      '<div class="pg" data-gallery>'
      '<div class="pg-main"><img src="%s" fetchpriority="high" alt="%s" />'
      '<button class="pg-nav prev" aria-label="Previous">&lsaquo;</button>'
      '<button class="pg-nav next" aria-label="Next">&rsaquo;</button>'
      '<span class="pg-counter">1 / %d</span></div>'
      '<div class="pg-thumbs">%s</div></div>'
      % (web(first, "l"), esc(k["title"]), len(k["images"]), "".join(thumbs)))

    desc_html = "".join("<p>%s</p>" % p for p in desc)
    specs_html = "".join("<li><span>%s</span><strong>%s</strong></li>" % (esc(s[0]), esc(s[1])) for s in specs)

    trail = [(t(lang,"home"),""),(t(lang,"navProducts"),"products"),(k["title"],slug)]
    bc = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{{ROOT}}">%s</a>'
          '<span class="sep">/</span><a href="{{ROOT}}products/">%s</a>'
          '<span class="sep">/</span><span class="current">%s</span></nav>'
          % (t(lang,"home"), t(lang,"navProducts"), esc(k["title"])))

    related_ids = [x for x in PRODUCT_ORDER if x != kid][:3]
    related = '<div class="card-grid">' + "".join(product_card(x, lang) for x in related_ids) + '</div>'

    buybox = ('<div class="pp-buy-wrap reveal"><p class="pp-lead"><span class="dot"></span>{{t:leadTime}}</p>'
              + (('<div class="pp-buy" data-shop-handle="%s"></div>' % slug) if shop_live() else '')
              + '<p class="pp-pay">{{t:payNote}}</p>'
              + '</div>')
    content = (
      '<section class="section subpage product-page">'
      '<div class="container">' + bc +
      '<div class="pp-grid">'
      '<div class="pp-copy">'
      '<p class="eyebrow pp-eyebrow reveal"><span class="tick"></span><span>%s</span></p>'
      '<h1 class="pp-title reveal">%s[[H1SUB]]</h1>'
      '[[PRICELINE]]'
      '[[TRANSFER]]'
      '<div class="pp-desc reveal">%s</div>'
      '<div class="pp-specs-wrap reveal"><p class="eyebrow" style="margin-bottom:6px"><span class="tick"></span><span>{{t:specification}}</span></p>'
      '<ul class="pp-specs">%s</ul></div>'
      '[[BUYBOX]]'
      '[[ACTIONS]]'
      '</div>'
      '<div class="pp-media reveal">%s</div>'
      '</div></div></section>'
      '<section class="section" style="padding-top:0">'
      '<div class="container"><div class="section-head related-head">'
      '<h2 class="section-title reveal">{{t:relatedTitle}}</h2></div>%s</div></section>'
      % (esc(eyebrow), esc(k["title"]), desc_html, specs_html, gallery, related))
    if kid in SALE_KIDS:
        priceline = ('<p class="pp-price reveal"><span class="pl">{{t:priceLabel}}</span> <span class="po">%s</span> <span class="pv sale">%s</span> <span class="ptag">%s</span></p>'
                     % (esc(PRICES[kid]), esc(PRICES_NEW[kid]), SALE_TAG))
    else:
        priceline = ('<p class="pp-price reveal"><span class="pl">{{t:priceLabel}}</span> <span class="pv">%s</span> <span class="ptag is-new">{{t:newTag}}</span></p>'
                     % esc(PRICES_NEW[kid]))
    priceline += split_html(kid, "pp-split reveal")
    content = content.replace('[[PRICELINE]]', priceline)
    _sp = SEO.PRODUCTS.get(lang, {}).get(kid)
    content = content.replace('[[H1SUB]]', ('<span class="pp-sub">%s</span>' % esc(_sp[0])) if (_sp and _sp[0]) else '')
    content = content.replace('[[BUYBOX]]', buybox)
    content = content.replace('[[TRANSFER]]', transfer_price_html(kid))
    content = content.replace('[[ACTIONS]]', product_actions(lang, kid))
    _i = content.index('</section>') + len('</section>')
    content = content[:_i] + order_section(lang, kid) + content[_i:]
    if pay_live():
        content += buy_dialog(lang, kid)

    # SEO
    composite = kid in ("bumpers", "wing", "skirts")
    seo_title = "%s — %s for %s | KARSUKI" % (k["title"], "FRP Carbon Parts" if composite else "Steel Panels", k["platform"])
    seo_desc = t(lang, k["blurb"])
    seo_kw = "%s, %s, Subaru, %s, Zeton Garage, KARSUKI" % (k["title"], k["platform"], "FRP carbon body parts" if composite else "steel body panels")
    ld_name = k["title"]
    _sp = SEO.PRODUCTS.get(lang, {}).get(kid)
    if _sp:
        jn, jt, jd, jk = _sp
        seo_title, seo_desc = jt, jd
        ld_name = jn or k["title"]
        seo_kw = jk + "," + SEO.KW[lang]
    ogimg = DOMAIN + hero_local

    ld = [
        {"@context":"https://schema.org","@type":"Product","name":ld_name,"alternateName":k["title"],
         "image":[ogimg] + [DOMAIN + img_local(p) for p in k["images"][1:5]],"description":seo_desc,"brand":{"@type":"Brand","name":"Zeton Garage"},
         "category":"Automotive body panels","material":"FRP composite with carbon fibre" if composite else "Steel",
         "url":canon(lang,slug),
         "offers":offers_ld(kid, canon(lang,slug))},
        breadcrumb_ld(lang, trail),
    ]
    jsonld = "\n".join(jsonld_script(o) for o in ld)
    return render(lang, slug, title=seo_title, desc=seo_desc,
        keywords=seo_kw,
        ogtype="product", ogimage=ogimg, ogalt=k["title"], jsonld=jsonld, content=content)

# ---- PRODUCTS HUB ----
def build_products(lang):
    trail = [(t(lang,"home"),""),(t(lang,"navProducts"),"products")]
    bc = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{{ROOT}}">%s</a>'
          '<span class="sep">/</span><span class="current">%s</span></nav>'
          % (t(lang,"home"), t(lang,"navProducts")))
    content = (
      '<section class="section subpage products">'
      '<div class="container">' + bc +
      '<div class="section-head"><p class="eyebrow reveal"><span class="tick"></span><span>{{t:prodEyebrow}}</span></p>'
      '<h1 class="section-title reveal">{{t:prodTitle}}</h1>'
      '<p class="section-lead reveal">{{t:prodLead}}</p></div>'
      + products_grid(lang) + '</div></section>')
    ld = [breadcrumb_ld(lang, trail)]
    return render(lang, "products", title="Products — Steel Body Kits for Subaru 22B & WRC | KARSUKI",
        desc=t(lang,"prodLead"), keywords="Subaru body kit, 22B, WRC, steel panels, Zeton Garage, KARSUKI products",
        ogtype="website", ogimage=OG_DEFAULT, ogalt="KARSUKI product range",
        jsonld="\n".join(jsonld_script(o) for o in ld), content=content)

# ---- ABOUT ----
def build_about(lang):
    trail = [(t(lang,"home"),""),(t(lang,"navAbout"),"about")]
    bc = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{{ROOT}}">%s</a>'
          '<span class="sep">/</span><span class="current">%s</span></nav>'
          % (t(lang,"home"), t(lang,"navAbout")))
    why = '<section class="why section"><div class="container"><div class="section-head">' \
          '<p class="eyebrow reveal"><span class="tick"></span><span>{{t:whyEyebrow}}</span></p>' \
          '<h2 class="section-title reveal">{{t:whyTitle}}</h2></div>' + why_grid() + '</div></section>'
    content = '<div class="subpage"><div class="container">' + bc + '</div>' + about_section() + why + '</div>'
    ld = [breadcrumb_ld(lang, trail)]
    return render(lang, "about", title="About KARSUKI — Official Asia Distributor for Zeton Garage | KARSUKI",
        desc=t(lang,"aboutP1"), keywords="About KARSUKI, Zeton Garage distributor Asia, Subaru steel panels",
        ogtype="website", ogimage=OG_DEFAULT, ogalt="About KARSUKI",
        jsonld="\n".join(jsonld_script(o) for o in ld), content=content)

# ---- CONTACT ----
def build_contact(lang):
    trail = [(t(lang,"home"),""),(t(lang,"navContact"),"contact")]
    bc = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{{ROOT}}">%s</a>'
          '<span class="sep">/</span><span class="current">%s</span></nav>'
          % (t(lang,"home"), t(lang,"navContact")))
    content = '<div class="subpage"><div class="container">' + bc + '</div>' + contact_section(True) + '</div>'
    ld = [breadcrumb_ld(lang, trail)]
    return render(lang, "contact", title="Contact KARSUKI — Start Your Subaru Steel Build | KARSUKI",
        desc=t(lang,"contactP"), keywords="Contact KARSUKI, Subaru body kit enquiry, WhatsApp, Zeton Garage Asia",
        ogtype="website", ogimage=OG_DEFAULT, ogalt="Contact KARSUKI",
        jsonld="\n".join(jsonld_script(o) for o in ld), content=content)

# ---- SOON ----
def build_soon(lang):
    slug = "wrc-dashboard-panel"
    trail = [(t(lang,"home"),""),(t(lang,"navProducts"),"products"),("WRC Dashboard Panel",slug)]
    bc = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{{ROOT}}">%s</a>'
          '<span class="sep">/</span><a href="{{ROOT}}products/">%s</a>'
          '<span class="sep">/</span><span class="current">WRC Dashboard Panel</span></nav>'
          % (t(lang,"home"), t(lang,"navProducts")))
    content = (
      '<section class="section subpage soon-page"><div class="container">' + bc +
      '<div class="soon-hero">'
      '<p class="eyebrow reveal" style="justify-content:center"><span class="tick"></span><span>{{t:inDev}}</span></p>'
      '<h1 class="section-title soon-big reveal">WRC Dashboard Panel</h1>'
      '<p class="soon-note reveal">{{t:soonNote}}</p>'
      '<div class="soon-loader" aria-hidden="true" style="max-width:340px;margin:0 auto 26px">'
      '<span class="soon-loading-label">Loading</span>'
      '<span class="soon-loader-track"><span class="soon-loader-fill"></span></span></div>'
      '<a href="{{ROOT}}contact/" class="btn btn-primary magnetic">{{t:notifyMe}}</a>'
      '</div></div></section>')
    ld = [breadcrumb_ld(lang, trail)]
    return render(lang, slug, title="WRC Dashboard Panel — Coming Soon | KARSUKI",
        desc="A pressed steel WRC dashboard panel is in development at KARSUKI. Register your interest.",
        keywords="WRC dashboard panel, Subaru WRC interior, KARSUKI, Zeton Garage",
        ogtype="website", ogimage=OG_DEFAULT, ogalt="WRC Dashboard Panel — coming soon",
        jsonld="\n".join(jsonld_script(o) for o in ld), content=content)

# =======================================================================
# SITEMAP + ROBOTS
# =======================================================================
def build_redirect(lang, target_slug):
    url = page_url(lang, target_slug)
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8" />'
            '<title>Redirecting…</title><meta name="robots" content="noindex" />'
            '<link rel="canonical" href="%s" /><meta http-equiv="refresh" content="0; url=%s" />'
            '<script>location.replace("%s"+location.hash);</script></head>'
            '<body><a href="%s">%s</a></body></html>' % (lang, canon(lang, target_slug), url, url, url, canon(lang, target_slug)))

def all_slugs():
    slugs = ["", "products", "about", "contact"]
    slugs += [KITS[k]["slug"] for k in PRODUCT_ORDER]
    return slugs

import datetime as _dt
LASTMOD = _dt.date.today().isoformat()

def build_sitemap():
    XH = 'xmlns:xhtml="http://www.w3.org/1999/xhtml"'
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" %s>' % XH]
    for slug in all_slugs():
        for L in LANGS:
            out.append("  <url>")
            out.append("    <loc>%s</loc>" % canon(L, slug))
            out.append("    <lastmod>%s</lastmod>" % LASTMOD)
            for A in LANGS:
                out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (LANG_META[A]["hl"], canon(A, slug)))
            out.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % canon("en", slug))
            out.append("  </url>")
    out.append("</urlset>")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))

def build_robots():
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)

# =======================================================================
# MAIN
# =======================================================================
def main():
    count = 0
    for L in LANGS:
        write_page(L, "", build_home(L)); count += 1
        write_page(L, "products", build_products(L)); count += 1
        write_page(L, "about", build_about(L)); count += 1
        write_page(L, "contact", build_contact(L)); count += 1
        write_page(L, "wrc-dashboard-panel", build_redirect(L, "22b-side-skirts")); count += 1
        write_page(L, "order-confirmed", build_thanks(L)); count += 1
        for _s in ("terms", "returns", "privacy"):
            write_page(L, _s, build_legal(L, _s)); count += 1
        for kid in PRODUCT_ORDER:
            write_page(L, KITS[kid]["slug"], build_product(L, kid)); count += 1
    build_sitemap()
    build_robots()
    build_cart_worker()
    print("Built %d pages across %d languages." % (count, len(LANGS)))
    print("Sitemap + robots.txt written.")

if __name__ == "__main__":
    main()
