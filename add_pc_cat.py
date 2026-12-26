with open("templates/index.html", "r", encoding="utf-8") as f:
    idx = f.read()

if "filterCards('PC'" not in idx:
    idx = idx.replace(
        '<button class="filter-btn extra-cat" style="display:none;" onclick="filterCards(\'GLORY\', this)">Glory</button>',
        '<button class="filter-btn extra-cat" style="display:none;" onclick="filterCards(\'GLORY\', this)">Glory</button>\n            <button class="filter-btn extra-cat" style="display:none;" onclick="filterCards(\'PC\', this)">PC</button>'
    )

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(idx)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

if '<option value="PC">' not in adm:
    adm = adm.replace(
        '<option value="GLORY">Glory</option>',
        '<option value="GLORY">Glory</option>\n                    <option value="PC">PC</option>'
    )

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ PC Category added to Web & Admin!")
