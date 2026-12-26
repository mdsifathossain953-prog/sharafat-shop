with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

code = code.replace('"title": "FF GLORY PRO", "cat": "COUPON"', '"title": "FF GLORY PRO", "cat": "GLORY"')
with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

adm = adm.replace('<option value="COUPON">COUPON</option>', '<option value="GLORY">Glory</option>')
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

with open("templates/index.html", "r", encoding="utf-8") as f:
    idx = f.read()

start_fb = idx.find('<div class="filter-bar">')
end_fb = idx.find('<div class="product-grid">')

new_fb = """<div class="filter-bar" style="flex-wrap: wrap;">
            <button class="filter-btn active" onclick="filterCards('ALL', this)">All</button>
            <button class="filter-btn" onclick="filterCards('NON ROOT', this)">NON ROOT</button>
            <button class="filter-btn" onclick="filterCards('ROOT', this)">ROOT</button>
            <button class="filter-btn extra-cat" style="display:none;" onclick="filterCards('IOS', this)">IOS / IPHONE</button>
            <button class="filter-btn extra-cat" style="display:none;" onclick="filterCards('GLORY', this)">Glory</button>
            <button class="filter-btn" id="moreCatBtn" onclick="toggleMoreCats()" style="background:#f1f5f9; color:#0f7a1c; border-color:#86efac;">More ⌄</button>
        </div>
        """

assert start_fb != -1 and end_fb != -1, "filter-bar not found"
idx = idx[:start_fb] + new_fb + idx[end_fb:]

toggle_js = """
        let catsExpanded = false;
        function toggleMoreCats() {
            catsExpanded = !catsExpanded;
            document.querySelectorAll('.extra-cat').forEach(el => {
                el.style.display = catsExpanded ? 'inline-block' : 'none';
            });
            document.getElementById('moreCatBtn').innerText = catsExpanded ? 'Less ⌃' : 'More ⌄';
        }
"""

if "function toggleMoreCats()" not in idx:
    idx = idx.replace("function filterCards(cat, btn) {", toggle_js + "\n        function filterCards(cat, btn) {")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(idx)

print("✅ More/Less toggle & Glory category added!")
