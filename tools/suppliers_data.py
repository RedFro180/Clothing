# Supplier directory for the dashboard (dataset `suppliers`). Run: python3 tools/suppliers_data.py
# Prices: seen on the seller's page on 2026-12-07 unless the note says "snippet" or "est.".
import json, os
D = "2026-12-07"
DH = dict(phone="(800) 542-5227", url="https://www.dharmatrading.com/", location="California (Mon–Fri 8–5 PT)", account="None: public site")
CQ = dict(phone="(888) 902-6886", email="customerservice@cottonique.com", url="https://www.cottonique.com/", account="None: retail site (wholesale page exists)")
RG = dict(url="https://rawganique.com/", account="None: retail site", location="USA / Canada")
LA = dict(phone="213-275-3120", email="orders@losangelesapparel.net", url="https://losangelesapparel.net/", location="1020 E 59th St, Los Angeles, CA 90001", account="Retail open; wholesale terms not confirmed")
HM = dict(email="hello@harvestandmill.com", url="https://harvestandmill.com/", account="None: retail site", location="USA")
BS = dict(phone="(866) 792-5265", url="https://www.blankstyle.com/", account="None stated")
N = "Natural blanks (dye-ready)"
ROWS = []
def add(group, product, company, what, fiber="", price="", min_order="", note="", **kw):
    ROWS.append(dict(id=f"s{len(ROWS)+1:03d}", group=group, product=product, company=company, what=what, fiber=fiber, price=price,
                     min_order=min_order, note=note, checked=D, **{k: kw.get(k, "") for k in ("account", "location", "phone", "email", "url", "contact_url")}))

# ---- Natural blanks ----
add(N, "Hoodie", "Dharma Trading Co.", "Adult Fleece Pullover Hoodie, white, made for dyeing", "100% ringspun cotton fleece, 7 oz (midweight, not heavy)", "$34.69 S–XL, $36.49 2X–3X", "1",
    "Sewn with cotton thread. The drawstring does not take dye. Closest true dye-ready hoodie found.", **{**DH, "url": "https://www.dharmatrading.com/products/adult-fleece-pullover-hoodie"})
add(N, "Hoodie", "Cottonique", "Men's Hypoallergenic French Terry Hoodie, Natural", "100% organic cotton French terry, 409 GSM (heavy)", "$95.00 retail", "1",
    "No dye or bleach, 100% cotton thread, cotton drawstring. Heaviest plastic-free option, at a retail price.", **CQ)
add(N, "Hoodie", "Los Angeles Apparel", "HF09 Garment Dye hoodie, Off White", "14 oz fleece, 100% cotton (per reseller)", "$78.00; reseller $49.54 (snippet)", "1",
    "Not labelled dye-ready and thread type is not stated: ask before buying. Made in Los Angeles.", **LA)
add(N, "Hoodie", "Royal Apparel", "Unisex Cotton Pullover Hoodie, PFD White", "100% combed ringspun cotton fleece, 7.2 oz", "$41.99 wholesale on Faire (snippet)", "$125 order on Faire",
    "Made in USA. Thread type not stated.", phone="866-769-2517", url="https://www.royalapparel.net/", contact_url="https://www.royalapparel.net/customer-service", location="91 Cabot Court, Hauppauge, NY 11788", account="Business account")
add(N, "Hoodie", "Rawganique", "Carmel Valley hoodie, Natural", "100% organic cotton, medium weight", "$69.95", "1", "Thread is cotton-covered polyester, so seams may dye lighter.", **RG)
# tees
add(N, "Tee", "Dharma Trading Co.", "Dharma Hemp T-Shirt, dye-ready", "55% hemp / 45% organic cotton, 7.5 oz", "$26.95, 2X $28.95", "1", "Mercerized cotton thread. The collar rib has 5% spandex.", **DH)
add(N, "Tee", "Dharma Trading Co.", "Gildan Ultra Cotton PFD tee", "100% cotton, 6.1 oz", "$4.25, 2X $6.99", "1", "Dye-ready, cotton thread. Cheapest option.", **DH)
add(N, "Tee", "Dharma Trading Co.", "Organic Cotton T-Shirt, dye-ready", "100% organic cotton", "$13.75", "1", "Cotton thread.", **DH)
add(N, "Tee", "Blankstyle (Port & Company)", "PC54PFD dye-ready tee", "100% cotton, 5.4 oz", "$5.28 S–XL, $7.18 2XL", "1", "100% cotton thread. Port & Company is SanMar's brand.", **BS)
add(N, "Tee", "Rawganique", "Montecito tee, Natural V2 (undyed)", "100% organic cotton", "$29.95", "1", "Choose V2: organic cotton thread (V1 is cotton-covered polyester). Made in USA.", **RG)
add(N, "Tee", "ONNO", "Hemp tee", "55% hemp / 45% organic cotton", "Retail $54; wholesale price behind login", "None",
    "Approved wholesale account. Their terms say blanks may not be resold online: ask whether dyed and printed pieces count.", url="https://onno.com/", contact_url="https://onno.com/wholesale-hemp-t-shirts", location="Boulder, CO", account="Approved wholesale account")
# sweatpants
add(N, "Sweatpants", "Cottonique", "Men's French Terry Jogger Sweatpants, Natural", "100% organic cotton, 409 GSM", "$85.00 retail", "1", "Cotton thread and drawstring; latex-free, spandex-free elastic (material not stated). Natural S–L was out of stock.", **CQ)
add(N, "Sweatpants", "Rawganique", "DEBUSSY elastic-free sweatpants, Natural", "100% organic cotton fleece", "$109.95", "1", "Pick the organic cotton thread option. JACK joggers ($129) have covered elastic.", **RG)
add(N, "Sweatpants", "Harvest & Mill", "SWP003N heavyweight sweatpants, undyed", "100% organic cotton heavyweight fleece", "$148.00 retail", "1", "Undyed and unbleached. Thread and waistband not stated.", **HM)
add(N, "Sweatpants", "Los Angeles Apparel", "HF04 Garment Dye sweatpants, Off White", "14 oz fleece", "$76.00", "1", "Not labelled dye-ready; thread not stated.", **LA)
# underwear
add(N, "Underwear", "Dharma Trading Co.", "Cotton Boxer Shorts, white", "100% woven cotton", "$8.29", "1", "Cotton thread. Ordinary elastic waistband (synthetic).", **DH)
add(N, "Underwear", "Cottonique", "Men's Drawstring Woven Boxer Shorts, Natural", "100% organic cotton", "$30.00 retail", "1", "No elastic: cotton drawstring, wooden button, cotton thread. Fully plastic-free.", **CQ)
add(N, "Underwear", "Cottonique", "Rib Elasticized Boxer Brief, Natural", "100% organic cotton rib", "$33.00 retail", "1", "Cotton-wrapped latex-free elastic. No fitted boxer brief without an elastic core was found anywhere.", **CQ)
add(N, "Underwear", "Rawganique", "CORBIN boxers, Natural", "100% organic cotton jersey, 190 GSM", "$41.95", "1", "Elastic-free, cotton thread, nut buttons.", **RG)
# socks
add(N, "Socks", "Rawganique", "MEADOWLANDS crew socks, Natural", "100% organic cotton, elastic-free", "$19.95 a pair", "1", "No synthetic at all, so expect them to slide down. Natural S–L was out of stock.", **RG)
add(N, "Socks", "Rawganique", "BUENA VISTA socks, Natural", "67% hemp / 33% organic cotton", "$20.95 a pair", "1", "No synthetic.", **RG)
add(N, "Socks", "Cottonique", "Elastic-Free Quarter Socks, Natural", "100% organic cotton", "$28.00 for 2 pairs", "1", "Quarter height.", **CQ)
add(N, "Socks", "Dharma Trading Co.", "Men's / Women's Cotton Socks, white", "90% mercerized cotton / 10% spandex", "$12.65 per 3-pack", "1", "Cheapest dyeable sock, but 10% spandex breaks the no-plastic rule.", **DH)
add(N, "Socks", "Harvest & Mill", "Natural-White Crew, undyed", "88% organic cotton / 10% nylon / 2% elastic", "$14 a pair, $38 for 3", "1", "Made in USA. 12% synthetic.", **HM)
# beanie
add(N, "Beanie", "Dharma Trading Co.", "Slouch Rib Beanie, white", "100% cotton rib, double layer", "$6.79", "1", "Cotton thread. Also: Pull On Cap $5.10, 100% Wool Beanie $24.95.", **DH)
add(N, "Beanie", "Cottonique", "Three-Way Beanie, Natural", "100% organic cotton, 800 GSM", "$30.00 retail", "1", "No dye.", **CQ)
add(N, "Beanie", "Hempy's", "100% European Hemp Beanie, Natural", "100% hemp", "$38.00", "1", "Made in Romania. No phone or email found on the site.", url="https://hempys.com/", account="None: retail site")
# cap
add(N, "Dad cap", "Dharma Trading Co.", "Baseball Cap, white", "Cotton twill, 6-panel, structured, brass adjuster", "$5.39", "1", "Page says it is NOT sewn with cotton thread, so seams stay white. Brim insert not stated.", **DH)
add(N, "Dad cap", "econscious", "EC7000 organic twill cap", "100% organic cotton washed twill, unstructured", "From $9.41 at resellers (snippet)", "1", "Thread and brim board not stated; white or natural colour not confirmed.", url="https://www.econscious.net/", account="Through distributors")
add(N, "Dad cap", "Hempy's", "Hemp Vintage Baseball Cap, Natural", "55% hemp / 45% organic cotton, brass buckle", "$39.00", "1", "Made in USA. No plastic-free blank cap was found: assume polyester thread and a plastic brim board.", url="https://hempys.com/", account="None: retail site")

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "docs", "intel", "data", "suppliers.json")
    json.dump(ROWS, open(out, "w"), indent=1, ensure_ascii=False); print(len(ROWS), "suppliers")
