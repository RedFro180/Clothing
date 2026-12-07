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

# ---- Common blanks (standard, cotton/poly allowed) ----
C = "Common blanks"
BSP = lambda path: {**BS, "url": "https://www.blankstyle.com/" + path}
add(C, "Hoodie", "Blankstyle (Independent Trading Co.)", "IND4000 heavyweight hoodie", "80/20 cotton/poly, 10 oz (some colours 70/30)", "$24.26 small cart → $20.37 bulk", "None", "Sizes XS–5XL. The maker's own site lists it from $40.", **BSP("ind4000-independent-trading-co-ind4000-heavyweight-hoodie"))
add(C, "Hoodie", "AS Colour", "5102 Stencil Hood", "80% cotton / 20% recycled polyester, 10.3 oz", "$54 (1–9), $40.50 (10–49), $36.45 (50+); wholesale needs login", "None", "Wholesale pricing only for decorated resale; tax certificate after login.", phone="+1 (213) 213-5531", email="support@ascolour.com", url="https://www.ascolour.com/stencil-hood-5102", location="Carson, CA", account="Wholesale account for best price")
add(C, "Tee", "Blankstyle (Comfort Colors)", "1717 garment-dyed heavyweight tee", "100% ring-spun cotton, 6.1 oz", "$10.38 → $8.71", "None", "Sizes S–4XL.", **BSP("1717-comfort-colors-garment-dyed-heavyweight-t-shirt"))
add(C, "Tee", "Blankstyle (Shaka Wear)", "SHMHSS max heavyweight tee", "100% cotton, 7.5 oz", "$6.37 → $4.42", "None", "Heavier and cheaper than the 1717.", **BSP("shaka-wear-shmhss-adult-75-oz-max-heavyweight-t-shirt"))
add(C, "Sweatpants", "Blankstyle (Independent Trading Co.)", "IND20PNT midweight fleece pants", "80/20 cotton/poly, 8.5 oz", "$21.52 → $18.07", "None", "Sizes XS–2XL only. Heavier: IND330PANT 10 oz $22.53 → $18.92 (black only).", **BSP("independent-trading-co-ind20pnt-midweight-fleece-pants"))
add(C, "Beanie", "Blankstyle (Yupoong)", "1501 heavyweight cuffed knit cap", "100% acrylic", "$5.40 → $4.53", "None", "Cheaper: Sportsman SP12 $4.03 → $3.38.", **BSP("1501-yupoong-heavyweight-cuffed-knit-cap"))
add(C, "Dad cap", "Blankstyle (Yupoong)", "6245CM unstructured dad hat", "100% cotton chino twill", "$9.07 → $7.61", "None", "Similar: Adams Optimum LP101 $8.49 → $7.13.", **BSP("6245cm-yupoong-dad-hat-unstructured-6-panel"))
add(C, "Dad cap", "CapWholesalers", "Blank caps incl. Yupoong, wholesale price for everyone", "", "6245CM about $7.25–8.12 (snippet)", "12 hats", "", email="info@capwholesalers.com", url="https://www.capwholesalers.com/", account="None")
add(C, "Underwear", "Los Angeles Apparel", "44043 men's baby rib boxer brief", "100% combed cotton, no spandex", "$16.00 retail; wholesale needs an account", "1", "No true wholesale 95/5 cotton/spandex boxer brief or boyshort blank was found. At $16 a blank, a $20 printed boxer brief loses money.", **{**LA, "contact_url": "https://losangelesapparel-imprintable.net/"})
add(C, "Underwear", "Printful (print on demand)", "All-over-print boxer briefs, printed and shipped per order", "Synthetic (polyester)", "$20.76 each with print (snippet); Printify from $25.45", "1", "No stock to hold, but the cost is above the $20 price before shipping.", url="https://www.printful.com/custom/mens/underwear/all-over-print-boxer-briefs", account="Free account")
add(C, "Socks", "Sock Club", "Custom knitted crew socks, design knitted in", "Cotton-rich blend with spandex", "$18.99 (30–59 pairs), $14.24 (60–119), $11.42 US-made at 120", "30 pairs", "No setup fee. 3 / 10 / 25 business days by tier.", phone="512-981-6437", email="custom@sockclub.com", url="https://custom.sockclub.com/products/custom-cotton-crew-socks", location="Austin, TX", account="None")
add(C, "Socks", "Sockologie", "Custom knit jacquard socks; also printed socks", "", "Knit $11.50 (100–299), $8.00 (300–799); printed $16.00 (12–49), $13.00 (50–149)", "100 pairs knit; 12 pairs printed", "20–45 days for knit.", url="https://sockologie.com/pages/custom-socks", account="None")
add(C, "Socks", "DeFeet", "Custom knitted socks, made in USA", "", "About $10 a pair (older page, snippet)", "60 pairs", "4–6 weeks in slow periods.", url="https://defeet.com/pages/defeet-custom2", account="None")

# ---- Distributors (many brands, account often needed) ----
DG = "Distributors"
add(DG, "All", "Blankstyle", "Blank apparel from most brands; sells to the public", "", "Tiered by cart value", "None", "Free shipping on PrimeBlanks orders from $69. Carries Independent, Comfort Colors, Shaka Wear, Yupoong, LA Apparel.", **{**BS, "contact_url": "https://www.blankstyle.com/support/contact"})
add(DG, "All", "ShirtSpace", "Blank apparel; sells to the public", "", "", "None", "Free shipping from $79.", phone="(877) 285-7606", url="https://www.shirtspace.com/", location="Vancouver, WA", account="None")
add(DG, "All", "JiffyShirts", "Blank apparel; sells to the public", "", "", "None", "Free shipping from $59.", url="https://www.jiffy.com/", account="None")
add(DG, "All", "SanMar", "Largest US wholesale distributor (Port & Company, District, many brands)", "", "Wholesale", "", "Warehouse in West Chester / Cincinnati, OH (snippet). Free freight around $200 (third-party).", phone="(800) 426-6399", email="sales@sanmar.com", url="https://www.sanmar.com/", location="Seattle area, WA", account="Resale certificate / business account; no public sales")
add(DG, "All", "S&S Activewear (owns alphabroder)", "Wholesale distributor: Independent, Comfort Colors, Bella+Canvas, Yupoong and more", "", "Wholesale behind login", "None (snippet)", "Free freight around $200 (third-party). Details from search results; the site blocked reading.", phone="(800) 523-2155", url="https://www.ssactivewear.com/", location="Bolingbrook, IL", account="Business account; resale certificate to avoid tax")
add(DG, "All", "TSC Apparel", "Wholesale distributor based in Ohio", "", "Wholesale", "", "Local pickup may be possible: ask. Details from directories; not confirmed on their site.", phone="(800) 289-5400", url="https://www.tscapparel.com/", location="Cincinnati / Blue Ash, OH", account="Wholesale only; resale certificate")
add(DG, "Hoodie", "Independent Trading Company (direct)", "Maker of the IND4000 hoodie and IND20PNT pants", "", "Retail on the site; wholesale with account", "None on in-stock goods", "Requires a valid resale certificate and an apparel business.", phone="877-366-9911", url="https://www.independenttradingco.com/", location="San Clemente, CA", account="Resale certificate")
add(DG, "Dad cap", "Flexfit LLC (Yupoong)", "Maker of Yupoong caps and beanies", "", "", "", "East: Hicksville, NY (800) 424-4464. West: Brea, CA.", phone="(866) 941-2555", email="blanksales@flexfit.com", url="https://www.flexfit.com/", location="Brea, CA and Hicksville, NY", account="Not stated")
add(DG, "All", "Wordans", "Blank apparel; sells to the public", "", "", "None", "Free shipping from $79.", phone="+1 509-890-0074", email="customerservice@wordans.com", url="https://www.wordans.com/", account="None")

# ---- Printing and embroidery services ----
PS = "Print and embroidery services"
add(PS, "All", "Stahls' Transfer Express", "Full-color DTF transfers (UltraColor Max) you press yourself; local pickup", "", "11×11 in: $6.66 each at 25–49, $6.05 at 50+; gang sheets as low as $0.03 per sq in", "None", "In Ohio. A heat press is needed to apply them.", phone="1-800-622-2280", email="info@transferexpress.com", url="https://www.transferexpress.com/", location="7650 Tyler Blvd, Mentor, OH 44060", account="Free account")
add(PS, "All", "Ninja Transfers", "DTF transfers by mail", "", "11×11 in: $10 each at 1–14 down to $3.50 at 250+; 22×24 in gang sheet $35", "None", "", url="https://ninjatransfers.com/", account="None")
add(PS, "All", "Local Threads", "Screen printing and embroidery", "", "Not published: ask for a quote", "24 pieces print; 12 pieces embroidery (snippet)", "Not confirmed that they accept blanks you supply: ask first.", phone="614-725-9005", email="ryan@localthreadsohio.com", url="https://localthreadsohio.com/", location="1021 Checkrein Ave, Columbus, OH 43229", account="None")
add(PS, "All", "Kent State TechStyleLAB", "Digital textile printing and embroidery lab", "", "Not published", "", "Prints and embroiders; sewing not confirmed.", url="https://www.kent.edu/fashion/techstylelab", location="Kent, OH", account="None")

# ---- Makers (cut and sew) ----
MK = "Makers (cut and sew)"
add(MK, "All", "Sew Valley", "Nonprofit zero-waste factory; knits including hoodies", "", "Quote", "", "First choice for a US-sewn Natural hoodie quote. Draft email is in docs/quote-emails.md.", phone="513-873-2481", email="shailah@sewvalley.org", url="https://www.sewvalley.org/", location="Cincinnati, OH", account="None")
add(MK, "All", "Edgington Studio", "Small-batch sewing, up to about 50 pieces", "", "Quote", "", "Call, or ask for an email address.", phone="304-220-0833", location="Wheeling, WV", account="None")
add(MK, "All", "Lefty Production Co.", "Development studio (1–50 pieces) and factory (50+)", "", "Quote", "50 for factory runs", "Reviews are mixed across sites.", url="https://www.leftyproductionco.com/", location="Los Angeles, CA", account="None")

# ---- Natural dyes, mordants, print paste ----
DY = "Dyes and mordants"
add(DY, "All", "Dharma Trading Co.", "Cheapest mordants and basics; also dyes and dye-ready blanks in one order", "", "Alum 5 lb $11.89; tannic acid 5 lb $70.85; ferrous sulfate 5 lb $22.85; soda ash 5 lb $6.25; aluminum acetate 500 g $19.69; madder extract 100 g $13.45; pre-reduced indigo 1 lb $53.60 (synthetic); sodium alginate 1 lb $26.89", "None", "Prices drop by pack size (1 / 5 / 25 lb).", **DH)
add(DY, "All", "Shepherd Textiles", "Bulk raw dyestuffs by the kilo", "", "Logwood chips 1 kg $119.95; madder root 1 kg $89.95; cutch extract 1 kg $59.95; pomegranate extract 1 kg $89.95; walnut hulls 1 kg $89.95", "None", "Best kilo prices found on raw dyestuffs.", email="info@shepherdtextiles.com", url="https://shepherdtextiles.com/", account="None")
add(DY, "All", "The Yarn Tree", "Widest US range of natural dyes and extracts, pound and kilo sizes", "", "Logwood extract 1 lb $191.60; weld extract 1 lb $228; guar gum 1 lb $36.50; fructose-vat indigo kit $30.65; natural indigo 1 lb $134", "None", "", email="info@theyarntree.com", url="https://theyarntree.com/", account="None")
add(DY, "All", "Maiwa", "Natural dyes, extracts and the best free how-to guides (naturaldyes.ca)", "", "Prices in Canadian dollars: madder root 2.5 kg C$96; logwood chips 1 kg C$105; gallnut extract 1 kg C$165; guar gum 1 kg C$45", "None", "Free shipping to the US over C$200; duties included at checkout.", url="https://maiwa.com/", contact_url="https://naturaldyes.ca/", location="Vancouver, BC, Canada", account="None; larger sizes at wholesale rates")
add(DY, "All", "Botanical Colors", "Natural dyes and extracts, widely used by small dye studios", "", "Not seen (site blocked reading)", "Wholesale: first order $750 on 500 g+ sizes (snippet)", "Check prices yourself; their guides are also good.", url="https://botanicalcolors.com/", location="Seattle, WA", account="Retail open; wholesale by application")
add(DY, "All", "Earthues", "Natural dye extracts; aluminum triformate (cold mordant)", "", "Natural indigo 16 oz $104.50; aluminum triformate 16 oz $41.80", "None", "", phone="206-661-3937", email="info@earthues.com", url="https://earthues.com/", location="Seattle area, WA", account="Wholesale page exists")
add(DY, "All", "Long Ridge Farm", "Raw dyestuffs by the ounce", "", "Madder root $1.75/oz; pomegranate rind $1.25/oz; walnut $2/oz", "None", "Good for small test amounts.", phone="(603) 313-8393", email="longridgefarm@gmail.com", url="https://longridgefarm.com/", location="116 Paine Rd, Westmoreland, NH", account="None")
add(DY, "All", "Jacquard Products", "Indigo kit and pre-reduced indigo", "", "Not captured", "", "", phone="800-442-0455", email="service@jacquardproducts.com", url="https://www.jacquardproducts.com/", location="Healdsburg, CA", account="Wholesale page exists")

# ---- Equipment ----
EQ = "Equipment"
add(EQ, "All", "WebstaurantStore", "Stainless stock pots, burners, thermometers, pH paper", "", "Stock pot with lid 20 qt $58.99, 32 qt $102.49, 40 qt $118.99; induction cooker $67.99–119.99; propane burner $58.49; probe thermometer $6.49–12.99; pH paper $6.29", "None", "Keep dye pots separate from food pots.", url="https://www.webstaurantstore.com/", account="None")
add(EQ, "All", "Dharma Trading Co.", "Screens, squeegees, scale, respirator", "", "Screen frame 16×20 in $32.79, 18×24 in $35.25; 14 in squeegee $21.29; pocket scale $12.99; 3M respirator $24.95; dust mask $2.95", "None", "Wear a mask when measuring dye and mordant powders.", **DH)

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "docs", "intel", "data", "suppliers.json")
    json.dump(ROWS, open(out, "w"), indent=1, ensure_ascii=False); print(len(ROWS), "suppliers")
