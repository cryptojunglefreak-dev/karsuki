# -*- coding: utf-8 -*-
"""Export the KARSUKI body-kit catalogue to a Shopify product-import CSV.
Run:  python3 shopify_export.py   ->  ../KARSUKI-shopify-products.csv
Import in Shopify: Products -> Import -> choose the CSV.
Handles = the website slugs, so the site's Add-to-cart buttons find each product."""
import csv, os, re
import build as B

OUT = os.path.join(B.OUT, "KARSUKI-shopify-products.csv")
IMG = B.DOMAIN + "/KARSUKI/"
MAX_IMAGES = 8

LEAD = ("<p><strong>Made to order.</strong> Lead time 1&ndash;4 weeks, then crated and shipped "
        "from Poland. Shipping is calculated at checkout by destination and order weight.</p>")

# variants: (option value, price EUR, compare-at EUR, packed weight grams, SKU)
# weights are packed-crate estimates; correct them in Shopify after the first real shipment
VARIANTS = {
    "wrc":     [("Complete kit", 8910, 9900, 75000, "KS-WRC-KIT")],
    "kit22b":  [("Complete kit", 8010, 8900, 70000, "KS-22B-KIT")],
    "bumpers": [("Front bumper", 900, 1000, 15000, "KS-22B-BMP-F"),
                ("Rear bumper", 810, 900, 14000, "KS-22B-BMP-R"),
                ("Front + Rear", 1710, 1900, 29000, "KS-22B-BMP-FR")],
    "wing":    [("Rear wing", 1530, 1700, 12000, "KS-22B-WING")],
    "fullset": [("Complete set", 10350, 11500, 130000, "KS-22B-FULL")],
}
OPTION_NAME = {"bumpers": "Bumper"}

HEADER = ["Handle", "Title", "Body (HTML)", "Vendor", "Type", "Tags", "Published",
          "Option1 Name", "Option1 Value", "Variant SKU", "Variant Grams",
          "Variant Inventory Tracker", "Variant Inventory Policy", "Variant Fulfillment Service",
          "Variant Price", "Variant Compare At Price", "Variant Requires Shipping",
          "Variant Taxable", "Variant Weight Unit", "Image Src", "Image Position",
          "Image Alt Text", "SEO Title", "SEO Description", "Status"]

def body_html(kid):
    k = B.KITS[kid]
    paras = "".join("<p>%s</p>" % p for p in k["desc"])
    specs = "".join("<li><strong>%s:</strong> %s</li>" % (s[0], s[1]) for s in k["specs"])
    return paras + "<ul>%s</ul>" % specs + LEAD

def rows():
    for kid in B.PRODUCT_ORDER:
        k = B.KITS[kid]
        images = [IMG + p.split("/")[-1] for p in k["images"]][:MAX_IMAGES]
        variants = VARIANTS[kid]
        n = max(len(images), len(variants))
        for i in range(n):
            r = dict.fromkeys(HEADER, "")
            r["Handle"] = k["slug"]
            if i == 0:
                r.update({
                    "Title": k["title"], "Body (HTML)": body_html(kid), "Vendor": "Zeton Garage",
                    "Type": "Body panels",
                    "Tags": "KARSUKI, steel body kit, %s, made to order" % k["platform"],
                    "Published": "TRUE", "Option1 Name": OPTION_NAME.get(kid, "Title"),
                    "SEO Title": "%s — %s | KARSUKI" % (k["title"], k["platform"]),
                    "SEO Description": re.sub(r"<[^>]+>|&nbsp;", " ", B.t("en", k["blurb"]))[:300],
                    "Status": "active"})
            if i < len(variants):
                val, price, cmp_, grams, sku = variants[i]
                r.update({
                    "Option1 Value": val if kid in OPTION_NAME else "Default Title",
                    "Variant SKU": sku, "Variant Grams": grams,
                    "Variant Inventory Policy": "continue", "Variant Fulfillment Service": "manual",
                    "Variant Price": "%.2f" % price, "Variant Compare At Price": "%.2f" % cmp_,
                    "Variant Requires Shipping": "TRUE", "Variant Taxable": "TRUE",
                    "Variant Weight Unit": "kg"})
            if i < len(images):
                r.update({"Image Src": images[i], "Image Position": i + 1,
                          "Image Alt Text": "%s — photo %d" % (k["title"], i + 1)})
            yield r

if __name__ == "__main__":
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        cnt = 0
        for r in rows():
            w.writerow(r); cnt += 1
    print("wrote", OUT, cnt, "rows")
