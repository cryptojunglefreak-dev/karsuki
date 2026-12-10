# -*- coding: utf-8 -*-
"""Terms, Returns and Privacy pages (English) for the KARSUKI web shop.
TEMPLATE TEXT - have it reviewed by a lawyer/accountant before relying on it.
Company details come from order_i18n.COMPANY."""
import html
import order_i18n as OI

def _e(s):
    return html.escape(s or "", quote=True)

def seller_block():
    c = OI.COMPANY
    lines = [c.get("name"), c.get("address"),
             ("NIP: " + c["nip"]) if c.get("nip") else "",
             ("EU VAT: " + c["vat_eu"]) if c.get("vat_eu") else "",
             ("Email: " + c["email"]) if c.get("email") else "",
             ("Phone: " + c["phone"]) if c.get("phone") else ""]
    return "<br />".join(_e(x) for x in lines if x)

def _page(title, updated, body):
    return ('<section class="section subpage legal-page"><div class="container legal">'
            '<p class="eyebrow"><span class="tick"></span><span>KARSUKI</span></p>'
            '<h1 class="section-title">%s</h1><p class="legal-updated">Last updated: %s</p>%s'
            '</div></section>' % (_e(title), _e(updated), body))

UPDATED = "9 December 2026"

def terms():
    d = OI.TRANSFER_DISCOUNT
    body = """
<h2>1. Seller</h2>
<p>%(seller)s</p>
<p>These Terms apply to orders for body panels and parts placed on www.karsuki.com, by online checkout or by the order form.</p>

<h2>2. Products</h2>
<p>We sell pressed steel body panels manufactured by Zeton Garage and composite (FRP and carbon) parts. Every order is produced for you after payment. Photos show typical finished parts and builds; parts are supplied unpainted. Like all hand-finished motorsport parts, they need professional test-fitting, preparation and paint before use, and fitting of steel panels requires welding by a qualified body shop.</p>

<h2>3. Prices and shipping</h2>
<p>Prices are in euro (EUR). The shipping cost for your delivery country and order weight is shown before you pay (online checkout) or on the pro forma invoice (bank transfer). Orders are shipped from Poland in a protective crate. For deliveries outside the European Union, import duties, taxes and customs fees charged in the destination country are paid by the buyer.</p>

<h2>4. How the contract is made</h2>
<p><strong>Online checkout (card, Apple Pay, Google Pay and other methods offered by Stripe):</strong> the contract is concluded when your payment is confirmed. You receive a confirmation and an invoice by email.</p>
<p><strong>Bank transfer:</strong> you send the order form, we email you a pro forma invoice with the total price including shipping, and the contract is concluded when your payment reaches our account. The pro forma invoice is valid for 7 days. Bank transfer orders receive a %(d)d%% discount on the product price.</p>

<h2>5. Payment</h2>
<p>Card and wallet payments are processed by Stripe Payments Europe. KARSUKI never receives or stores your card details. PayPal payments are processed by PayPal. Bank transfers are made to the account shown on the pro forma invoice.</p>

<h2>6. Production and delivery</h2>
<p>Production takes 1&ndash;4 weeks from payment. We then hand the crate to the carrier and email you the tracking number. Transit time depends on the destination. Please give a correct delivery address and a phone number for the carrier. Check the crate on delivery and note any visible damage on the carrier's delivery document; then email us photos.</p>

<h2>7. Right of withdrawal (consumers in the EU)</h2>
<p>If you buy as a consumer, you may withdraw from the contract within 14 days from the day you receive the goods, without giving a reason. Details and a model withdrawal form are on the <a href="/returns/">Returns</a> page. This right does not apply to business customers.</p>

<h2>8. Complaints and legal guarantee</h2>
<p>Consumers have statutory rights if goods do not conform to the contract. Send complaints to %(email)s with your order number, a description and photos. We reply within 14 days. Damage caused by incorrect fitting, welding, modification or painting is not a lack of conformity. For business customers, liability under statutory warranty is excluded to the extent permitted by law.</p>

<h2>9. Law and disputes</h2>
<p>These Terms are governed by Polish law. If you are a consumer, this does not remove the protection given to you by the mandatory law of your country of residence. Consumers may also use out-of-court complaint and redress procedures, for example through their local consumer authority.</p>
""" % {"seller": seller_block(), "d": d, "email": _e(OI.COMPANY.get("email"))}
    return _page("Terms of Sale", UPDATED, body)

def returns():
    c = OI.COMPANY
    body = """
<h2>Your 14-day right of withdrawal</h2>
<p>If you buy as a consumer in the European Union, you may withdraw from the contract within 14 days from the day you, or a person you name other than the carrier, receive the goods.</p>
<p>To withdraw, send us a clear statement by email to %(email)s before the 14 days end. You may use the model form below, but you do not have to.</p>

<h2>Returning the goods</h2>
<ul>
<li>Send the goods back to us, in their crate or equivalent protective packaging, within 14 days of telling us you withdraw.</li>
<li><strong>You pay the direct cost of returning the goods.</strong> Because the parts travel as crated freight, this cost can be significant; as a guide it is similar to the shipping cost of your order.</li>
<li>You are liable for any reduced value caused by handling beyond what is needed to check the goods, for example fitting, cutting, drilling, welding or painting.</li>
</ul>

<h2>Refund</h2>
<p>We refund all payments received from you, including the original standard delivery cost, within 14 days of receiving your withdrawal, using the same payment method. We may hold the refund until we have received the goods back or you have shown that you sent them.</p>

<h2>Damaged in transit or not as described</h2>
<p>Email %(email)s with photos of the crate and the parts. These cases are handled as complaints under our <a href="/terms/">Terms</a>, at no cost to you.</p>

<h2>Model withdrawal form</h2>
<div class="legal-box"><p>To: %(seller)s</p>
<p>I/We hereby give notice that I/We withdraw from my/our contract of sale of the following goods: ______<br />
Ordered on / received on: ______<br />
Name of consumer(s): ______<br />
Address of consumer(s): ______<br />
Date: ______</p></div>
""" % {"email": _e(c.get("email")), "seller": seller_block()}
    return _page("Returns and Withdrawal", UPDATED, body)

def privacy():
    body = """
<h2>Who is responsible</h2>
<p>The controller of your personal data is:<br />%(seller)s</p>

<h2>What we collect and why</h2>
<ul>
<li><strong>Orders and enquiries:</strong> name, company name and VAT number (if given), email, phone, delivery and billing address, the products you order and your messages. We use them to prepare quotes, perform the contract, ship your order and answer you (GDPR Art. 6(1)(b)).</li>
<li><strong>Invoices and accounting:</strong> we keep invoice data to meet our tax obligations (Art. 6(1)(c)).</li>
<li><strong>Security and claims:</strong> limited data to prevent fraud and to establish or defend legal claims (Art. 6(1)(f)).</li>
</ul>

<h2>Who receives the data</h2>
<p>We use these service providers, each only for its task: Stripe (card and wallet payments; card details go directly to Stripe), PayPal (if you choose it), Cloudflare (calculating the checkout price), Web3Forms (delivering the order form to our email), our invoicing and accounting software and accountant, GitHub Pages (hosting this website), Google Fonts (loading the website fonts), and the carrier or freight forwarder that delivers your crate. Some providers process data outside the EEA (for example in the USA) under the EU&ndash;US Data Privacy Framework or standard contractual clauses.</p>

<h2>How long we keep it</h2>
<p>Order and invoice data: for 5 years from the end of the year in which the tax obligation arose, as required by Polish tax law. Enquiries that did not lead to an order: up to 3 years, then deleted.</p>

<h2>Your rights</h2>
<p>You may ask for access to your data, correction, deletion, restriction of processing, data portability, and you may object to processing based on our legitimate interest. Write to %(email)s. You also have the right to lodge a complaint with the Polish data protection authority, Prezes Urz&#281;du Ochrony Danych Osobowych (uodo.gov.pl), or the authority in your country.</p>

<h2>Cookies</h2>
<p>This website does not use advertising or analytics cookies. Stripe and PayPal set their own cookies on their payment pages to process payments securely and prevent fraud.</p>
""" % {"seller": seller_block(), "email": _e(OI.COMPANY.get("email"))}
    return _page("Privacy Policy", UPDATED, body)

PAGES = {"terms": ("Terms of Sale", terms), "returns": ("Returns and Withdrawal", returns),
         "privacy": ("Privacy Policy", privacy)}
