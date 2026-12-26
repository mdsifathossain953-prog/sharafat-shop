with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_home_ret = 'return render_template("index.html", user=user, orders=my_orders, panels=panels, panels_json=json.dumps(panels), msg=request.args.get("msg", ""), err=request.args.get("err", ""))'
new_home_ret = '''all_deps = read_json("deposits.json", [])
    my_deps = [d for d in all_deps if norm_phone(d.get("phone", "")) == norm_phone(phone)][::-1] if phone else []
    return render_template("index.html", user=user, orders=my_orders, deposits=my_deps, panels=panels, panels_json=json.dumps(panels), msg=request.args.get("msg", ""), err=request.args.get("err", ""))'''

assert old_home_ret in code, "home return not found"
code = code.replace(old_home_ret, new_home_ret, 1)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    idx = f.read()

L, R = chr(60), chr(62)
s_f = idx.find(f'{L}div id="tab-fund"')
e_f = idx.find(f'{L}div id="tab-reset"')
assert s_f != -1 and e_f != -1, "tab-fund not found"

premium_fund_ui = (
    f'{L}div id="tab-fund" class="page-section"{R}\n'
    '        {% if user %}\n'
    f'        {L}div style="display:grid; grid-template-columns: 1fr 1fr; background:#fff; padding:5px; border-radius:14px; box-shadow:0 2px 8px rgba(0,0,0,0.06); margin-bottom:12px;"{R}\n'
    f'            {L}button type="button" id="subTabAdd" onclick="switchFundSub(\x27add\x27)" style="background:#0f7a1c; color:#fff; border:none; padding:11px 6px; border-radius:10px; font-weight:bold; font-size:13px; cursor:pointer; display:flex; align-items:center; justify-content:center; gap:6px;"{R}⊕ Add Money{L}/button{R}\n'
    f'            {L}button type="button" id="subTabHist" onclick="switchFundSub(\x27hist\x27)" style="background:transparent; color:#334155; border:none; padding:11px 6px; border-radius:10px; font-weight:bold; font-size:13px; cursor:pointer; display:flex; align-items:center; justify-content:center; gap:6px;"{R}🕒 Deposit History {L}span style="background:#e2e8f0; color:#0f172a; padding:2px 7px; border-radius:10px; font-size:11px;"{R}{{{{ deposits|length }}}}{L}/span{R}{L}/button{R}\n'
    f'        {L}/div{R}\n\n'
    f'        {L}div id="fundSubAdd"{R}\n'
    f'            {L}div class="card-box" style="border-radius:16px; padding:16px;"{R}\n'
    f'                {L}div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:12px;"{R}\n'
    f'                    {L}div style="display:flex; gap:10px; align-items:center;"{R}\n'
    f'                        {L}div style="width:40px; height:40px; border-radius:10px; background:#dcfce7; color:#16a34a; display:flex; align-items:center; justify-content:center; font-size:20px;"{R}🪙{L}/div{R}\n'
    f'                        {L}div{R}{L}strong style="font-size:15px; color:#0f172a; display:block;"{R}Enter Deposit Amount{L}/strong{R}{L}small style="color:#64748b; font-size:11px;"{R}আপনার অ্যাকাউন্টে টাকা যোগ করুন সহজেই{L}/small{R}{L}/div{R}\n'
    f'                    {L}/div{R}\n'
    f'                    {L}span style="border:1px solid #cbd5e1; padding:4px 9px; border-radius:12px; font-size:11px; font-weight:bold; color:#334155;"{R}৳10 - ৳50,000{L}/span{R}\n'
    f'                {L}/div{R}\n\n'
    f'                {L}form action="/deposit" method="POST"{R}\n'
    f'                    {L}input type="hidden" id="inPayMethod" name="method" value="bKash"{R}\n'
    f'                    {L}div style="background:#f1f5f9; border-radius:12px; padding:12px 14px; display:flex; align-items:center; gap:8px; margin-bottom:14px; border:1.5px solid #e2e8f0;"{R}\n'
    f'                        {L}span style="font-size:24px; font-weight:900; color:#16a34a;"{R}৳{L}/span{R}\n'
    f'                        {L}input type="number" id="depAmt" name="amount" value="100" min="10" max="50000" required style="border:none; background:transparent; font-size:24px; font-weight:900; color:#0f172a; margin:0; padding:0; width:100%; outline:none;"{R}\n'
    f'                    {L}/div{R}\n\n'
    f'                    {L}div style="display:grid; grid-template-columns: repeat(3, 1fr); gap:10px; margin-bottom:14px;"{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(100)" style="background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}+৳100{L}/button{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(200)" style="background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}+৳200{L}/button{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(500)" style="position:relative; background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}{L}span style="position:absolute; top:-8px; right:4px; background:#ef4444; color:#fff; font-size:9px; padding:2px 5px; border-radius:8px;"{R}+10%{L}/span{R}+৳500{L}/button{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(1000)" style="position:relative; background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}{L}span style="position:absolute; top:-8px; right:4px; background:#ef4444; color:#fff; font-size:9px; padding:2px 5px; border-radius:8px;"{R}+15%{L}/span{R}+৳1,000{L}/button{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(2000)" style="position:relative; background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}{L}span style="position:absolute; top:-8px; right:4px; background:#ef4444; color:#fff; font-size:9px; padding:2px 5px; border-radius:8px;"{R}+20%{L}/span{R}+৳2,000{L}/button{R}\n'
    f'                        {L}button type="button" onclick="setQuickAmt(5000)" style="position:relative; background:#fff; border:1.5px solid #e2e8f0; border-radius:10px; padding:11px 4px; font-weight:bold; font-size:13px; color:#0f172a; cursor:pointer;"{R}{L}span style="position:absolute; top:-8px; right:4px; background:#ef4444; color:#fff; font-size:9px; padding:2px 5px; border-radius:8px;"{R}+30%{L}/span{R}+৳5,000{L}/button{R}\n'
    f'                    {L}/div{R}\n\n'
    f'                    {L}div style="display:flex; gap:10px; align-items:center; margin-bottom:10px; padding-top:8px; border-top:1px solid #f1f5f9;"{R}\n'
    f'                        {L}div style="width:36px; height:36px; border-radius:10px; background:#e0e7ff; color:#2563eb; display:flex; align-items:center; justify-content:center; font-size:18px;"{R}💳{L}/div{R}\n'
    f'                        {L}div{R}{L}strong style="font-size:14px; color:#0f172a; display:block;"{R}Select Payment Method{L}/strong{R}{L}small style="color:#64748b; font-size:11px;"{R}যে মাধ্যমে টাকা পাঠাতে চান সেটা নির্বাচন করুন{L}/small{R}{L}/div{R}\n'
    f'                    {L}/div{R}\n\n'
    f'                    {L}div style="display:grid; grid-template-columns: repeat(3, 1fr); gap:8px; margin-bottom:10px;"{R}\n'
    f'                        {L}button type="button" id="mBtn-bKash" onclick="setPayMethod(\x27bKash\x27, \x2701710084547\x27, \x27#e2136e\x27)" style="padding:10px 4px; border-radius:10px; border:2px solid #e2136e; background:#fdf2f8; color:#e2136e; font-weight:bold; font-size:12px; cursor:pointer;"{R}✔ bKash{L}/button{R}\n'
    f'                        {L}button type="button" id="mBtn-Nagad" onclick="setPayMethod(\x27Nagad\x27, \x2701710084547\x27, \x27#f97316\x27)" style="padding:10px 4px; border-radius:10px; border:1.5px solid #cbd5e1; background:#fff; color:#334155; font-weight:bold; font-size:12px; cursor:pointer;"{R}Nagad{L}/button{R}\n'
    f'                        {L}button type="button" id="mBtn-Rocket" onclick="setPayMethod(\x27Rocket\x27, \x2701605304467\x27, \x27#8b5cf6\x27)" style="padding:10px 4px; border-radius:10px; border:1.5px solid #cbd5e1; background:#fff; color:#334155; font-weight:bold; font-size:12px; cursor:pointer;"{R}Rocket{L}/button{R}\n'
    f'                    {L}/div{R}\n\n'
    f'                    {L}div id="payInfoCard" class="bkash-card" style="margin-bottom:10px;"{R}\n'
    f'                        {L}p style="font-size:12px;"{R}নিচের {L}b id="payMethodLabel"{R}bKash{L}/b{R} নম্বরে {L}b{R}Send Money{L}/b{R} করুন:{L}/p{R}\n'
    f'                        {L}strong id="payNumText" style="color:#e2136e; font-size:18px;"{R}01710084547{L}/strong{R}\n'
    f'                        {L}button type="button" id="payCopyBtn" onclick="navigator.clipboard.writeText(document.getElementById(\x27payNumText\x27).innerText); alert(\x27নম্বর কপি হয়েছে!\x27)" style="background:#e2136e; color:white; border:none; padding:4px 10px; border-radius:6px; margin-left:6px; font-weight:bold; cursor:pointer;"{R}Copy{L}/button{R}\n'
    f'                    {L}/div{R}\n\n'
    f'                    {L}input type="text" id="trxInput" name="trxid" placeholder="bKash Transaction ID (TrxID) লিখুন" required{R}\n'
    f'                    {L}button type="submit" id="depSubmitBtn" class="big-btn" style="background:#0f7a1c; margin-top:4px;"{R}✔ Submit Deposit Request{L}/button{R}\n'
    f'                {L}/form{R}\n'
    f'            {L}/div{R}\n'
    f'        {L}/div{R}\n\n'
    f'        {L}div id="fundSubHist" style="display:none;"{R}\n'
    f'            {L}div class="card-box" style="border-radius:16px; padding:16px;"{R}\n'
    f'                {L}div style="display:flex; gap:10px; align-items:center; margin-bottom:14px;"{R}\n''  const cur = parseInt(inp.value) || 0;\n'
'  inp.value = cur + val;\n'
'}\n'
)
if "function switchFundSub" not in idx:
idx = idx.replace(f"{L}script{R}", extra_js, 1)
with open("templates/index.html", "w", encoding="utf-8") as f:
f.write(idx)
print("✅ Premium Add Money & Deposit History UI updated!")
