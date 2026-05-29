# -*- coding: utf-8 -*-
"""
كاروسيل تعليمي - تركيب النواة وخصائصها
إعداد: Israa Youssuf Samara
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="كاروسيل فيزياء نووية",
    page_icon="⚛️",
    layout="wide"
)

HTML_CONTENT = r"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>تركيب النواة وخصائصها</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
<script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
<style>
:root{--bg:#080810;--bg2:#0e0e22;--card:#111130;--fg:#dce4f0;--muted:#6a7a9a;--accent:#f0a030;--accent2:#00d4aa;--proton:#ff4444;--neutron:#4499ff;--border:rgba(240,160,48,.12);--glow:rgba(240,160,48,.25)}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Cairo',sans-serif;background:var(--bg);color:var(--fg);overflow:hidden;height:100vh;-webkit-font-smoothing:antialiased}
::-webkit-scrollbar{width:6px}::-webkit-scrollbar-track{background:transparent}::-webkit-scrollbar-thumb{background:var(--muted);border-radius:3px}
.carousel{position:relative;width:100vw;height:100vh;overflow:hidden}
.slide{position:absolute;inset:0;opacity:0;transform:translateY(40px) scale(.98);transition:opacity .7s cubic-bezier(.4,0,.2,1),transform .7s cubic-bezier(.4,0,.2,1);pointer-events:none;overflow-y:auto;overflow-x:hidden;display:flex;justify-content:center;align-items:flex-start;padding:70px 40px 90px}
.slide.active{opacity:1;transform:translateY(0) scale(1);pointer-events:auto}
.slide-inner{max-width:1140px;width:100%}
.slide-accent{position:absolute;top:0;left:0;right:0;height:3px;opacity:.7}
.nav-btn{position:fixed;top:50%;transform:translateY(-50%);width:48px;height:48px;background:rgba(14,14,34,.85);border:1px solid var(--border);border-radius:50%;color:var(--accent);font-size:1rem;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:all .3s;z-index:200;backdrop-filter:blur(12px)}
.nav-btn:hover{background:rgba(240,160,48,.12);border-color:var(--accent);transform:translateY(-50%) scale(1.12)}
.nav-btn.prev{left:18px}.nav-btn.next{right:18px}
.dots{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);display:flex;gap:9px;z-index:200;background:rgba(14,14,34,.8);padding:9px 22px;border-radius:28px;border:1px solid var(--border);backdrop-filter:blur(12px)}
.dot{width:9px;height:9px;border-radius:50%;background:var(--muted);cursor:pointer;transition:all .35s;opacity:.45}
.dot.active{background:var(--accent);opacity:1;transform:scale(1.4);box-shadow:0 0 10px var(--glow)}
.dot:hover{opacity:.85;transform:scale(1.2)}
.counter{position:fixed;top:20px;left:20px;z-index:200;background:rgba(14,14,34,.8);padding:7px 16px;border-radius:20px;border:1px solid var(--border);backdrop-filter:blur(12px);font-size:.82rem;color:var(--muted)}
.counter b{color:var(--accent);font-size:1rem}
.card{background:var(--card);padding:22px 26px;border-radius:14px;border:1px solid rgba(100,180,255,.08);margin-bottom:16px}
.card h2{font-size:1.35rem;font-weight:800;margin-bottom:12px;padding-bottom:10px;border-bottom:2px solid var(--border)}
.card h3{font-size:1.08rem;font-weight:700;margin:16px 0 8px}
.card p,.card li{font-size:.94rem;line-height:1.85;color:#b8c8da}
.card ul{padding-right:20px}
.formula{background:rgba(100,200,255,.05);border:1px solid rgba(100,200,255,.15);border-radius:10px;padding:16px 22px;margin:12px 0;text-align:center;direction:ltr;font-size:1.1rem;letter-spacing:.5px}
.formula .hl{color:var(--accent);font-weight:700}
.formula .hl2{color:var(--accent2);font-weight:600}
.example{background:linear-gradient(135deg,rgba(240,160,48,.07),rgba(240,160,48,.02));border:1px solid rgba(240,160,48,.2);border-radius:10px;padding:16px 20px;margin:12px 0}
.example .etitle{color:var(--accent);font-weight:700;font-size:.98rem;margin-bottom:6px}
.example p{color:#d8d0b8!important;font-size:.92rem!important}
.keypoint{background:linear-gradient(135deg,rgba(0,212,170,.06),rgba(0,212,170,.02));border-right:4px solid var(--accent2);border-radius:0 10px 10px 0;padding:14px 18px;margin:12px 0}
.keypoint.warn{border-right-color:var(--proton);background:linear-gradient(135deg,rgba(255,68,68,.06),rgba(255,68,68,.02))}
.keypoint p{color:#b0e8d0!important}
.keypoint.warn p{color:#f0b8b8!important}
.step{background:rgba(100,180,255,.04);border:1px solid rgba(100,180,255,.08);border-radius:8px;padding:10px 14px;margin:8px 0;display:flex;align-items:flex-start;gap:10px}
.step-num{display:inline-flex;align-items:center;justify-content:center;min-width:26px;height:26px;background:var(--accent);color:#000;border-radius:50%;font-weight:800;font-size:.78rem;flex-shrink:0}
.tbl{width:100%;border-collapse:collapse;margin:12px 0;font-size:.9rem}
.tbl th{background:rgba(100,180,255,.1);color:var(--accent2);padding:9px 14px;border:1px solid rgba(100,180,255,.12);font-weight:700}
.tbl td{background:rgba(0,0,0,.2);padding:9px 14px;border:1px solid rgba(100,180,255,.06)}
.btn{display:inline-flex;align-items:center;gap:8px;padding:10px 24px;border-radius:10px;border:none;font-family:'Cairo';font-weight:700;font-size:.95rem;cursor:pointer;transition:all .3s}
.btn-accent{background:linear-gradient(135deg,var(--accent),#d08020);color:#000}
.btn-accent:hover{transform:translateY(-2px);box-shadow:0 6px 24px var(--glow)}
.btn-outline{background:transparent;border:1px solid var(--border);color:var(--fg)}
.btn-outline:hover{border-color:var(--accent);color:var(--accent)}
.btn-toggle{padding:8px 18px;border-radius:8px;border:1px solid rgba(100,180,255,.15);background:rgba(100,180,255,.05);color:var(--muted);font-family:'Cairo';font-weight:600;font-size:.85rem;cursor:pointer;transition:all .3s}
.btn-toggle.on{border-color:var(--accent2);color:var(--accent2);background:rgba(0,212,170,.1);box-shadow:0 0 12px rgba(0,212,170,.15)}
.btn-toggle.on-red{border-color:var(--proton);color:var(--proton);background:rgba(255,68,68,.1);box-shadow:0 0 12px rgba(255,68,68,.15)}
.btn-toggle.on-gold{border-color:var(--accent);color:var(--accent);background:rgba(240,160,48,.1);box-shadow:0 0 12px var(--glow)}
.input-group{display:flex;align-items:center;gap:8px;margin:8px 0}
.input-group label{color:var(--muted);font-size:.88rem;min-width:100px}
.input-group input,.input-group select{background:rgba(0,0,0,.3);border:1px solid rgba(100,180,255,.12);border-radius:8px;padding:8px 14px;color:var(--fg);font-family:'Cairo';font-size:.9rem;direction:ltr;text-align:left;flex:1;max-width:200px;outline:none;transition:border-color .3s}
.input-group input:focus,.input-group select:focus{border-color:var(--accent)}
.legend{display:flex;gap:18px;justify-content:center;margin:8px 0}
.legend span{display:flex;align-items:center;gap:6px;font-size:.85rem;color:var(--muted)}
.ldot{width:13px;height:13px;border-radius:50%;display:inline-block}
.ldot.p{background:var(--proton)}.ldot.n{background:var(--neutron)}
canvas.sim{border-radius:12px;border:1px solid rgba(100,180,255,.1);background:#060614;display:block;margin:0 auto}
.three-wrap{border-radius:14px;overflow:hidden;border:1px solid rgba(100,180,255,.1);background:#050512;position:relative}
.three-wrap canvas{display:block}
.cover-bg{position:absolute;inset:0;z-index:0}
.cover-content{position:relative;z-index:1;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:70vh}
.cover-title{font-size:2.6rem;font-weight:900;color:#fff;text-shadow:0 0 40px var(--glow);margin-bottom:12px;animation:fadeUp .8s ease both}
.cover-sub{font-size:1.1rem;color:var(--accent2);margin-bottom:30px;animation:fadeUp .8s .15s ease both;opacity:0}
.cover-hook{font-size:1.5rem;font-weight:800;color:var(--accent);background:rgba(240,160,48,.06);border:1px solid rgba(240,160,48,.2);padding:18px 36px;border-radius:14px;margin-bottom:30px;animation:fadeUp .8s .3s ease both;opacity:0}
.cover-author{color:var(--muted);font-size:.92rem;animation:fadeUp .8s .45s ease both;opacity:0}
.cover-btn{animation:fadeUp .8s .6s ease both;opacity:0}
@keyframes fadeUp{from{opacity:0;transform:translateY(25px)}to{opacity:1;transform:translateY(0)}}
@keyframes pulse{0%,100%{box-shadow:0 0 20px var(--glow)}50%{box-shadow:0 0 40px var(--glow),0 0 60px rgba(240,160,48,.15)}}
.bar-wrap{background:rgba(255,255,255,.04);border-radius:6px;height:20px;overflow:hidden;margin-top:6px}
.bar-fill{height:100%;border-radius:6px;transition:width .6s ease}
.summary-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:16px 0}
.summary-item{background:rgba(100,180,255,.04);border:1px solid rgba(100,180,255,.08);border-radius:10px;padding:16px;text-align:center}
.summary-item .num{font-size:2rem;font-weight:900;color:var(--accent)}
.summary-item .lbl{font-size:.85rem;color:var(--muted);margin-top:4px}
.quiz-option{display:block;width:100%;text-align:right;padding:12px 18px;margin:6px 0;background:rgba(100,180,255,.04);border:1px solid rgba(100,180,255,.1);border-radius:10px;color:var(--fg);font-family:'Cairo';font-size:.92rem;cursor:pointer;transition:all .3s}
.quiz-option:hover{border-color:var(--accent);background:rgba(240,160,48,.06)}
.quiz-option.correct{border-color:var(--accent2)!important;background:rgba(0,212,170,.12)!important;color:var(--accent2)!important}
.quiz-option.wrong{border-color:var(--proton)!important;background:rgba(255,68,68,.08)!important;color:#f0a0a0!important}
.js-plotly-plot .plotly .modebar{display:none!important}
@media(max-width:768px){
.slide{padding:60px 18px 90px}
.cover-title{font-size:1.8rem}
.cover-hook{font-size:1.15rem;padding:14px 20px}
.formula{font-size:.9rem;padding:12px 14px}
.card{padding:16px 18px}
.card h2{font-size:1.15rem}
.nav-btn{width:40px;height:40px;font-size:.85rem}
.nav-btn.prev{left:8px}.nav-btn.next{right:8px}
}
@media(prefers-reduced-motion:reduce){
.slide{transition:opacity .3s ease}
*{animation-duration:0s!important}
}
</style>
</head>
<body>
<div class="carousel" id="carousel">

<div class="slide active" id="s0">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent),transparent)"></div>
<div class="cover-bg"><canvas id="coverCanvas"></canvas></div>
<div class="cover-content">
<div class="cover-title">&#x269B;&#xFE0F; تركيب النواة وخصائصها</div>
<div class="cover-sub">Nucleus Structure &amp; its Properties &mdash; فيزياء نووية تفاعلية</div>
<div class="cover-hook">"لماذا النواة أكثف جسم في الكون؟"</div>
<div class="cover-author">إعداد: Israa Youssuf Samara</div>
<div class="cover-btn" style="margin-top:24px">
<button class="btn btn-accent" onclick="goSlide(1)" style="animation:pulse 2s infinite"><i class="fas fa-play"></i> ابدأ التعلم</button>
</div>
</div>
</div>

<div class="slide" id="s1">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent2),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--accent2)">&#x269B;&#xFE0F; بنية النواة <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Structure of the Nucleus</span></h2>
<p>الذرة تتكون من <b style="color:var(--proton)">نواة موجبة الشحنة</b> في المركز والكترونات سالبة تدور حولها. رغم أن حجم النواة لا يتجاوز <b style="color:var(--accent)">1/100,000</b> من حجم الذرة، إلا أن <b>99.9% من كتلتها تتركز فيها</b>.</p>
<div class="example"><div class="etitle">تشبيه من الحياة اليومية</div><p>لو كان حجم الذرة بحجم ملعب كرة قدم، فالنواة ستكون بحجم <b>حبة رمل</b> في المنتصف... لكنها تحمل 99.9% من وزن الملعب بأكمله!</p></div>
<table class="tbl">
<tr><th>الجسيم</th><th>الرمز</th><th>الشحنة</th><th>الكتلة (amu)</th><th>في النموذج</th></tr>
<tr><td><b>البروتون</b></td><td style="direction:ltr">p</td><td style="color:var(--proton)">موجبة (+e)</td><td style="direction:ltr">1.00728</td><td><span class="ldot p" style="vertical-align:middle"></span> أحمر</td></tr>
<tr><td><b>النيوترون</b></td><td style="direction:ltr">n</td><td style="color:var(--neutron)">متعادلة (0)</td><td style="direction:ltr">1.00867</td><td><span class="ldot n" style="vertical-align:middle"></span> أزرق</td></tr>
</table>
<p style="margin-top:8px">يُطلق على كل منهما اسم <b style="color:var(--accent)">نيوكليون (Nucleon)</b></p>
</div>
<div class="card">
<h3 style="color:var(--accent2)">الرمز النووي</h3>
<div class="formula" style="font-size:1.5rem;padding:20px">
<sup style="font-size:1rem;color:var(--accent)">A</sup><sub style="font-size:1rem;color:var(--accent2)">Z</sub><span style="font-size:1.6rem;font-weight:800">X</span>
<br><br>
<span style="font-size:.85rem;color:var(--muted)">A = العدد الكتلي = Z + N &nbsp;|&nbsp; Z = عدد البروتونات &nbsp;|&nbsp; N = عدد النيوترونات</span>
</div>
</div>
<div class="card">
<h3 style="color:var(--accent2)">نموذج ثلاثي الأبعاد تفاعلي</h3>
<div class="input-group" style="justify-content:center;margin-bottom:12px">
<label>اختر النواة:</label>
<select id="nucSelect" onchange="updateNucleus3D()">
<option value="4He">هيليوم-4 (2p+2n)</option>
<option value="12C" selected>كربون-12 (6p+6n)</option>
<option value="16O">أكسجين-16 (8p+8n)</option>
<option value="56Fe">حديد-56 (26p+30n)</option>
<option value="208Pb">رصاص-208 (82p+126n)</option>
</select>
</div>
<div class="legend"><span><span class="ldot p"></span> Proton</span><span><span class="ldot n"></span> Neutron</span></div>
<div class="three-wrap" id="nucleus3dWrap" style="height:380px;margin:10px auto"></div>
<p style="text-align:center;color:var(--muted);font-size:.8rem"><i class="fas fa-mouse-pointer"></i> اسحب للتدوير &bull; عجلة الماوس للتكبير</p>
</div>
</div>
</div>

<div class="slide" id="s2">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--neutron),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--neutron)"><i class="fas fa-ruler-combined"></i> خصائص النواة <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Nucleus Properties</span></h2>
<h3>1. نصف القطر (r)</h3>
<div class="formula">r = r<sub>0</sub> &times; A<sup>1/3</sup> &nbsp;&rarr;&nbsp; <span class="hl2">r<sub>0</sub> = 1.2 &times; 10<sup>-15</sup> m</span></div>
<h3>2. الحجم (V)</h3>
<div class="formula">V = <sup>4</sup>/<sub>3</sub> &pi; r<sup>3</sup> = <sup>4</sup>/<sub>3</sub> &pi; r<sub>0</sub><sup>3</sup> &times; A</div>
<p><b style="color:var(--accent)">الاستنتاج:</b> الحجم يتناسب طردياً مع A</p>
<h3>3. الكتلة (m)</h3>
<div class="formula">m &asymp; m<sub>nuc</sub> &times; A &nbsp;&rarr;&nbsp; <span class="hl2">m<sub>nuc</sub> &asymp; 1.66 &times; 10<sup>-27</sup> kg</span></div>
<h3>4. الكثافة (&rho;)</h3>
<div class="formula">&rho; = m/V = <span class="hl">(m<sub>nuc</sub> &times; A)</span> / <span class="hl2">(<sup>4</sup>/<sub>3</sub> &pi; r<sub>0</sub><sup>3</sup> &times; A)</span> = ثابت!</div>
<div class="keypoint"><p><b>العدد الكتلي A يُختصر من البسط والمقام!</b> الكثافة ثابتة لجميع النوى &asymp; <b style="color:var(--accent)">2.3 &times; 10<sup>17</sup> kg/m&sup3;</b></p></div>
<div class="example"><div class="etitle">ماذا يعني هذا الرقم؟</div><p>لو كانت الأرض مكونة من مادة نووية فقط، لكان حجمها كرة نصف قطرها <b>180 متر فقط</b> (بحجم مبنى سكني) مع نفس الكتلة!</p></div>
</div>
<div class="card">
<h3 style="color:var(--neutron)">آلة حاسبة تفاعلية</h3>
<div class="input-group"><label>اختر النواة:</label>
<select id="propSelect" onchange="calcProps()">
<option value="4He">هيليوم-4</option><option value="12C">كربون-12</option><option value="56Fe" selected>حديد-56</option><option value="208Pb">رصاص-208</option><option value="238U">يورانيوم-238</option>
</select></div>
<div id="propResult" style="margin-top:12px"></div>
</div>
</div>
</div>

<div class="slide" id="s3">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,#a855f7,transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:#a855f7"><i class="fas fa-atom"></i> النظائر ووحدة الكتلة الذرية <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Isotopes & AMU</span></h2>
<h3>ما هي النظائر؟</h3>
<p>ذرات لنفس العنصر (نفس Z) لكنها تختلف في عدد النيوترونات N، وبالتالي في A.</p>
<div class="example"><div class="etitle">تشبيه</div><p>سيارتان من نفس الموديل واللون (نفس البروتونات)، لكن إحداهما بمحرك أكبر (نيوترونات أكثر). المظهر متطابق، لكن الأداء مختلف.</p></div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-bottom:16px">
<div class="card" style="text-align:center"><div style="font-size:1.2rem;font-weight:800;color:#a855f7">كربون-12</div><div style="font-size:1.1rem;color:var(--accent);direction:ltr;margin:6px 0">12<sub>6</sub>C</div><div style="font-size:.88rem;color:var(--muted)">Z=6 &bull; N=6 &bull; A=12<br><span style="color:var(--accent2)">مستقر ✓</span></div><canvas id="iso12" class="sim" width="180" height="180" style="margin-top:10px"></canvas></div>
<div class="card" style="text-align:center"><div style="font-size:1.2rem;font-weight:800;color:#a855f7">كربون-13</div><div style="font-size:1.1rem;color:var(--accent);direction:ltr;margin:6px 0">13<sub>6</sub>C</div><div style="font-size:.88rem;color:var(--muted)">Z=6 &bull; N=7 &bull; A=13<br><span style="color:var(--accent2)">مستقر ✓</span></div><canvas id="iso13" class="sim" width="180" height="180" style="margin-top:10px"></canvas></div>
<div class="card" style="text-align:center"><div style="font-size:1.2rem;font-weight:800;color:#a855f7">كربون-14</div><div style="font-size:1.1rem;color:var(--accent);direction:ltr;margin:6px 0">14<sub>6</sub>C</div><div style="font-size:.88rem;color:var(--muted)">Z=6 &bull; N=8 &bull; A=14<br><span style="color:var(--proton)">مشع ☢</span></div><canvas id="iso14" class="sim" width="180" height="180" style="margin-top:10px"></canvas></div>
</div>
<div class="card">
<h3 style="color:#a855f7">وحدة الكتلة الذرية (amu)</h3>
<div class="formula"><span class="hl">1 amu = 1/12 كتلة 12C</span><br><span style="font-size:.85rem;color:var(--muted)">= 1.660539 &times; 10<sup>-27</sup> kg = 931.5 MeV/c&sup2;</span></div>
<div class="keypoint"><p><b>14C</b> نظير مشع يُستخدم في <b style="color:var(--accent)">تحديد العمر بالكربون المشع</b> (مثل معرفة عمر المومياوات والآثار القديمة)!</p></div>
</div>
</div>
</div>

<div class="slide" id="s4">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--proton),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--proton)"><i class="fas fa-bolt"></i> القوة النووية القوية <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Why Doesn't the Nucleus Explode?</span></h2>
<p>البروتونات موجبة الشحنة وتتنافر كهربائياً. فلماذا لا تتباعد وتنفجر النواة؟</p>
<div class="example"><div class="etitle">تشبيه</div><p>مغناطيسان مقلوبان (متنافران). لو ضغطتهما بقوة شديدة بيدك، سيمتصان بعضهما! هذه "يدك" هي <b>القوة النووية القوية</b> — تجاذب هائل يعمل فقط عند المسافات الصغيرة جداً.</p></div>
<h3 style="color:var(--proton)">محاكاة تفاعلية: القوى بين النيوكليونات</h3>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;justify-content:center">
<button class="btn-toggle on-red" id="togCoulomb" onclick="toggleForce('coulomb')"><i class="fas fa-expand-arrows-alt"></i> التنافر الكهربائي</button>
<button class="btn-toggle on" id="togStrong" onclick="toggleForce('strong')"><i class="fas fa-compress-arrows-alt"></i> القوة النووية القوية</button>
<button class="btn-toggle" id="togNet" onclick="toggleForce('net')"><i class="fas fa-equals"></i> القوة الصافية</button>
</div>
<div style="display:flex;align-items:center;gap:12px;justify-content:center;margin:10px 0">
<label style="color:var(--muted);font-size:.85rem">أبعد بروتون:</label>
<input type="range" id="forceSlider" min="0" max="100" value="0" style="direction:ltr;flex:1;max-width:300px;accent-color:var(--accent)" oninput="updateForceSim()">
<span id="forceDist" style="color:var(--accent);font-size:.85rem;direction:ltr;min-width:60px">0.0 fm</span>
</div>
<canvas id="forceCanvas" class="sim" width="700" height="420"></canvas>
</div>
<div class="card">
<h3 style="color:var(--proton)">خصائص القوة النووية</h3>
<ul>
<li><b>تعمل بين جميع النيوكليونات</b> (p-p, p-n, n-n) — لا تعتمد على الشحنة</li>
<li><b>قصيرة المدى جداً:</b> أقل من 3 fm (3&times;10<sup>-15</sup> m)</li>
<li><b>أقوى بكثير</b> من قوة كولوم عند المسافات القصيرة</li>
<li>تنخفض بشكل أُسي مع المسافة (أسرع بكثير من 1/r&sup2;)</li>
</ul>
<div class="keypoint warn"><p><b>حرك المنزلق للأمام</b> وشاهد كيف تضعف القوة النووية بسرعة بينما يبقى التنافر الكهربائي — هذا يفسر لماذا تحتاج النوى الثقيلة لنيوترونات إضافية!</p></div>
</div>
</div>
</div>

<div class="slide" id="s5">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent2),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--accent2)"><i class="fas fa-mountain"></i> نطاق الاستقرار <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Stability Valley</span></h2>
<p>النوى المستقرة تقع ضمن <b style="color:var(--accent)">نطاق ضيق</b> في مخطط N مقابل Z.</p>
<h3>عوامل الاستقرار:</h3>
<ul>
<li><b>نسبة N/Z:</b> للنوى الخفيفة (Z&le;20) &asymp; 1. للثقيلة تحتاج نيوترونات أكثر</li>
<li><b>لا نوى مستقرة ببروتونات فقط</b> (عدا H-1)</li>
<li><b>لا نوى مستقرة بـ Z &gt; 82</b> (الرصاص أثقل عنصر مستقر)</li>
</ul>
<div id="stabilityChart" style="height:460px;margin:10px 0"></div>
</div>
<div class="card">
<h3 style="color:var(--accent2)">استكشاف نسبة N/Z</h3>
<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start">
<div style="flex:1;min-width:200px">
<div class="input-group"><label>Z:</label><input type="range" id="zSlider" min="1" max="92" value="26" style="direction:ltr;accent-color:var(--accent2)" oninput="updateNZ()"><span id="zVal" style="color:var(--accent);min-width:30px">26</span></div>
<div class="input-group"><label>N:</label><input type="range" id="nSlider" min="0" max="150" value="30" style="direction:ltr;accent-color:var(--accent2)" oninput="updateNZ()"><span id="nVal" style="color:var(--accent);min-width:30px">30</span></div>
</div>
<div id="nzResult" style="flex:1;min-width:200px"></div>
</div>
</div>
</div>
</div>

<div class="slide" id="s6">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--accent)"><i class="fas fa-equals"></i> تكافؤ الكتلة والطاقة <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Mass-Energy Equivalence</span></h2>
<div class="step"><span class="step-num">1</span><div><b>الملاحظة:</b> آينشتاين (1905) لاحظ أن كتلة الجسم تتغير عند إضافة أو سحب طاقة منه</div></div>
<div class="step"><span class="step-num">2</span><div><b>الافتراض:</b> الطاقة لها كتلة مرادفة والكتلة لها طاقة مرادفة</div></div>
<div class="step"><span class="step-num">3</span><div><b>النتيجة:</b> من النسبية الخاصة:</div></div>
<div class="formula" style="font-size:2rem;padding:28px;letter-spacing:3px"><span class="hl">E = mc&sup2;</span></div>
<div style="text-align:right;color:var(--muted);font-size:.88rem;direction:ltr;display:inline-block">E (J) &nbsp;|&nbsp; m (kg) &nbsp;|&nbsp; c = 3&times;10<sup>8</sup> m/s</div>
<div class="example"><div class="etitle">كم طاقة في 1 غرام من المادة؟</div><p>E = 0.001 &times; (3&times;10<sup>8</sup>)<sup>2</sup> = <b style="color:var(--accent)">9&times;10<sup>13</sup> J = 25 مليار كيلوواط-ساعة</b><br>تكفي لتشغيل مدينة بحجم عمان لمدة 3 سنوات!</p></div>
</div>
<div class="card">
<h3 style="color:var(--accent)">التحويل العملي في الفيزياء النووية</h3>
<div class="formula"><span class="hl">1 amu = 931.5 MeV</span><br><span style="font-size:.82rem;color:var(--muted)">الصيغة الأكثر استخداماً: E = &Delta;m &times; 931.5 MeV</span></div>
<div class="input-group" style="justify-content:center"><label>&Delta;m (amu):</label>
<input type="number" id="dmInput" value="0.00240" step="0.00001" oninput="calcE()">
</div>
<div id="eResult" style="margin-top:10px"></div>
</div>
</div>
</div>

<div class="slide" id="s7">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent2),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--accent2)"><i class="fas fa-link"></i> طاقة الربط النووية <span style="font-weight:400;font-size:.85rem;color:var(--muted)">Binding Energy</span></h2>
<div class="example"><div class="etitle">تشبيه</div><p>مغناطيسات ملتصقة بقوة. الطاقة اللازمة لفصلها = "طاقة الربط". في النواة، الطاقة اللازمة لفصل جميع النيوكليونات هي <b>طاقة الربط النووية</b>.</p></div>
<h3>عيب الكتلة (Mass Defect)</h3>
<p>كتلة النواة <b style="color:var(--proton)">أقل</b> من مجموع كتل مكوناتها المنفصلة! أين ذهب الفرق؟</p>
<div class="keypoint"><p>فرق الكتلة تحول إلى <b style="color:var(--accent)">طاقة ربط</b> محبوسة داخل النواة (وفق E=mc&sup2;)</p></div>
<div class="formula">&Delta;m = Z&middot;m<sub>p</sub> + N&middot;m<sub>n</sub> &minus; M<br><span style="font-size:.82rem;color:var(--muted)">m<sub>p</sub>=1.00728 &nbsp;|&nbsp; m<sub>n</sub>=1.00867 &nbsp;|&nbsp; M=الكتلة الفعلية</span></div>
<div class="formula" style="border-color:rgba(240,160,48,.3)"><span class="hl">BE = &Delta;m &times; 931.5 MeV</span> &nbsp;&nbsp;&rarr;&nbsp;&nbsp; <span class="hl2">BE/A = BE / A</span></div>
</div>
<div class="card">
<h3 style="color:var(--accent2)">حاسبة طاقة الربط</h3>
<div class="input-group" style="justify-content:center"><label>اختر النواة:</label>
<select id="beSelect" onchange="calcBE()">
<option value="2H">ديوتيريوم 2H</option><option value="4He">هيليوم-4</option><option value="12C" selected>كربون-12</option><option value="56Fe">حديد-56</option><option value="235U">يورانيوم-235</option>
</select></div>
<div id="beResult" style="margin-top:12px"></div>
</div>
<div class="card">
<h3 style="color:var(--accent2)">منحنى طاقة الربط لكل نيوكليون</h3>
<div id="beChart" style="height:400px;margin:10px 0"></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px" id="beBars"></div>
</div>
</div>
</div>

<div class="slide" id="s8">
<div class="slide-accent" style="background:linear-gradient(90deg,transparent,var(--accent),transparent)"></div>
<div class="slide-inner">
<div class="card">
<h2 style="color:var(--accent)"><i class="fas fa-flag-checkered"></i> خلاصة الدرس</h2>
<div class="summary-grid">
<div class="summary-item"><div class="num">r=r<sub>0</sub>A<sup>1/3</sup></div><div class="lbl">نصف قطر النواة</div></div>
<div class="summary-item"><div class="num">2.3&times;10<sup>17</sup></div><div class="lbl">الكثافة (kg/m&sup3;)</div></div>
<div class="summary-item"><div class="num">931.5</div><div class="lbl">1 amu = ? MeV</div></div>
<div class="summary-item"><div class="num">8.79</div><div class="lbl">أعلى BE/A (MeV)</div></div>
</div>
</div>
<div class="card">
<h3 style="color:var(--accent)">النقاط الأساسية</h3>
<ul>
<li>النواة تتكون من بروتونات ونيوترونات، وكثافتها ثابتة لجميع النوى</li>
<li>القوة النووية القوية قصيرة المدى وتعمل بين جميع النيوكليونات</li>
<li>النوى المستقرة تقع في نطاق ضيق من مخطط N/Z</li>
<li>تحول الكتلة إلى طاقة (E=mc&sup2;) هو أساس الطاقة النووية</li>
<li>الاندماج (نوى خفيفة) والانشطار (نوى ثقيلة) كلاهما يحرر طاقة</li>
</ul>
</div>
<div class="card">
<h3 style="color:var(--accent)"><i class="fas fa-question-circle"></i> سؤال تفاعلي</h3>
<p style="margin-bottom:10px">أي من النوى التالية الأكثر استقراراً؟</p>
<button class="quiz-option" onclick="checkQuiz(this,false)">A) الديوتيريوم 2H (BE/A = 1.11 MeV)</button>
<button class="quiz-option" onclick="checkQuiz(this,true)">B) الحديد-56 56Fe (BE/A = 8.79 MeV)</button>
<button class="quiz-option" onclick="checkQuiz(this,false)">C) اليورانيوم-235 235U (BE/A = 7.59 MeV)</button>
<button class="quiz-option" onclick="checkQuiz(this,false)">D) الليثيوم-6 6Li (BE/A = 5.33 MeV)</button>
<div id="quizFeedback" style="margin-top:10px"></div>
</div>
<div style="text-align:center;margin-top:20px">
<button class="btn btn-accent" onclick="goSlide(0)" style="margin:0 8px"><i class="fas fa-redo"></i> إعادة من البداية</button>
</div>
<div style="text-align:center;margin-top:24px;padding-top:16px;border-top:1px solid var(--border);color:var(--muted);font-size:.82rem">
إعداد: <b style="color:var(--accent)">Israa Youssuf Samara</b> &nbsp;|&nbsp; Nuclear Physics Interactive Learning Experience
</div>
</div>
</div>

</div>

<div class="counter"><span class="current" id="slideNum">1</span> / 9</div>
<button class="nav-btn prev" onclick="prevSlide()" aria-label="السابق"><i class="fas fa-chevron-right"></i></button>
<button class="nav-btn next" onclick="nextSlide()" aria-label="التالي"><i class="fas fa-chevron-left"></i></button>
<div class="dots" id="dots"></div>

<script type="importmap">
{"imports":{"three":"https://unpkg.com/three@0.160.0/build/three.module.js","three/addons/":"https://unpkg.com/three@0.160.0/examples/jsm/"}}
</script>

<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const ND={"2H":{Z:1,N:1,M:2.01355},"4He":{Z:2,N:2,M:4.00150},"12C":{Z:6,N:6,M:11.99671},"13C":{Z:6,N:7,M:13.00335},"14C":{Z:6,N:8,M:13.99995},"16O":{Z:8,N:8,M:15.99053},"56Fe":{Z:26,N:30,M:55.92066},"62Ni":{Z:28,N:34,M:61.91298},"107Ag":{Z:47,N:60,M:106.87989},"208Pb":{Z:82,N:126,M:207.94168},"235U":{Z:92,N:143,M:234.99346},"238U":{Z:92,N:146,M:238.04362}};
const STABLE=[[1,0],[1,1],[2,2],[3,3],[3,4],[4,5],[5,5],[5,6],[6,6],[6,7],[7,7],[7,8],[8,8],[8,9],[8,10],[9,10],[10,10],[10,11],[10,12],[11,12],[12,12],[12,13],[12,14],[13,14],[14,14],[14,15],[14,16],[15,16],[16,16],[16,17],[16,18],[16,20],[17,18],[17,20],[18,18],[18,20],[18,22],[19,20],[19,22],[20,20],[20,22],[20,23],[20,24],[20,26],[20,28],[21,24],[21,26],[22,26],[22,27],[22,28],[23,28],[24,28],[24,30],[25,30],[26,28],[26,30],[26,31],[26,32],[27,32],[28,30],[28,32],[28,34],[28,36],[29,34],[29,36],[30,34],[30,36],[30,38],[30,40],[31,36],[31,38],[32,38],[32,40],[32,42],[33,40],[33,42],[34,42],[34,44],[34,48],[35,44],[35,46],[36,46],[36,48],[36,50],[37,48],[38,48],[38,50],[38,52],[39,50],[39,52],[40,50],[40,51],[40,52],[40,54],[40,56],[41,52],[41,54],[42,50],[42,52],[42,54],[42,56],[44,56],[44,58],[44,60],[46,58],[46,60],[46,62],[46,64],[47,60],[47,62],[48,66],[48,68],[48,70],[50,62],[50,64],[50,66],[50,68],[50,69],[50,70],[50,72],[50,74],[52,70],[52,72],[52,74],[52,76],[52,78],[54,78],[54,80],[54,82],[56,81],[56,82],[58,82],[58,84],[60,82],[60,84],[60,86],[60,88],[62,88],[62,90],[62,92],[64,90],[64,92],[64,94],[66,94],[66,96],[66,98],[66,100],[68,98],[68,100],[68,102],[70,100],[70,102],[70,104],[70,106],[72,104],[72,106],[72,108],[72,110],[74,110],[74,112],[74,114],[74,116],[76,116],[76,118],[78,117],[78,118],[78,120],[79,118],[80,118],[80,120],[80,121],[80,122],[80,124],[80,126],[82,122],[82,124],[82,125],[82,126],[83,126]];
const UNSTABLE=[[4,4],[5,4],[8,7],[8,11],[12,4],[14,6],[16,12],[20,18],[20,30],[30,28],[40,50],[50,60],[50,76],[56,40],[70,80],[82,128],[84,126],[86,136],[88,138],[90,140],[92,143],[92,146],[94,147],[96,150]];
const BE_DATA=[[2,1.11],[3,2.83],[4,7.07],[6,5.33],[7,5.61],[9,6.46],[10,6.48],[11,6.93],[12,7.68],[14,7.48],[16,7.98],[19,7.78],[20,8.03],[23,7.99],[24,8.26],[27,8.33],[28,8.45],[32,8.49],[35,8.52],[40,8.55],[45,8.60],[48,8.67],[51,8.68],[52,8.67],[56,8.79],[58,8.73],[59,8.71],[62,8.79],[64,8.78],[65,8.74],[70,8.74],[75,8.70],[80,8.72],[85,8.72],[90,8.71],[96,8.67],[100,8.60],[107,8.55],[112,8.52],[120,8.50],[127,8.39],[130,8.48],[140,8.29],[150,8.28],[160,8.18],[170,8.06],[184,7.87],[197,7.92],[200,7.90],[206,7.88],[208,7.87],[210,7.85],[220,7.75],[232,7.60],[235,7.59],[238,7.57],[240,7.55],[250,7.45]];
const MP=1.00728,MN=1.00867,R0=1.2e-15,AMU_KG=1.660539e-27;
let cur=0;const TOTAL=9;
const slides=document.querySelectorAll('.slide');
const dotsEl=document.getElementById('dots');
for(let i=0;i<TOTAL;i++){const d=document.createElement('div');d.className='dot'+(i===0?' active':'');d.onclick=()=>goSlide(i);dotsEl.appendChild(d);}

window.goSlide=function(n){
  if(n<0||n>=TOTAL||n===cur)return;
  const prev=cur;cur=n;
  slides[prev].classList.remove('active');slides[cur].classList.add('active');
  dotsEl.children[prev].classList.remove('active');dotsEl.children[cur].classList.add('active');
  document.getElementById('slideNum').textContent=cur+1;
  onEnter(cur);onLeave(prev);
};
window.nextSlide=()=>goSlide(cur+1);
window.prevSlide=()=>goSlide(cur-1);
document.addEventListener('keydown',e=>{
  if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')return;
  if(e.key==='ArrowLeft'||e.key==='ArrowDown')nextSlide();
  else if(e.key==='ArrowRight'||e.key==='ArrowUp')prevSlide();
});
let touchX=0;
document.addEventListener('touchstart',e=>{touchX=e.touches[0].clientX;},{passive:true});
document.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-touchX;if(Math.abs(dx)>60){dx<0?nextSlide():prevSlide();}},{passive:true});

const scenes={};
function onEnter(n){
  if(n===0)initCover();if(n===1)initNucleus3D();if(n===2)calcProps();
  if(n===3)drawIsotopes();if(n===4)initForceSim();
  if(n===5){renderStability();updateNZ();}if(n===6)calcE();
  if(n===7){calcBE();renderBECurve();}
}
function onLeave(n){if(scenes[n]){if(scenes[n].dispose)scenes[n].dispose();delete scenes[n];}}

function initCover(){
  const cv=document.getElementById('coverCanvas');if(!cv)return;
  const ctx=cv.getContext('2d');let w=cv.width=window.innerWidth,h=cv.height=window.innerHeight;
  const particles=[];for(let i=0;i<100;i++){particles.push({x:Math.random()*w,y:Math.random()*h,r:Math.random()*2+.5,vx:(Math.random()-.5)*.3,vy:(Math.random()-.5)*.3,color:Math.random()>.5?'rgba(255,68,68,':'rgba(68,153,255,',alpha:Math.random()*.5+.2});}
  const nucP=[];const golden=(1+Math.sqrt(5))/2;
  for(let i=0;i<20;i++){const theta=Math.acos(1-2*(i+.5)/20);const phi=2*Math.PI*i/golden;const r=35+Math.random()*10;nucP.push({x:r*Math.sin(theta)*Math.cos(phi),y:r*Math.sin(theta)*Math.sin(phi),z:r*Math.cos(theta),isP:i<10,ph:Math.random()*Math.PI*2});}
  let anim;function draw(){
    ctx.fillStyle='rgba(8,8,16,.15)';ctx.fillRect(0,0,w,h);
    const t=performance.now()/1000;const cx=w/2,cy=h/2-30;
    const grd=ctx.createRadialGradient(cx,cy,0,cx,cy,120);
    grd.addColorStop(0,'rgba(240,160,48,0.06)');grd.addColorStop(1,'rgba(240,160,48,0)');ctx.fillStyle=grd;ctx.fillRect(0,0,w,h);
    nucP.sort((a,b)=>a.z-b.z);nucP.forEach(p=>{
      const rot=t*.4;const rx=p.x*Math.cos(rot)-p.z*Math.sin(rot);const rz=p.x*Math.sin(rot)+p.z*Math.cos(rot);
      const ry=p.y+Math.sin(t*1.5+p.ph)*2;const sc=.6+rz/200;
      ctx.beginPath();ctx.arc(cx+rx*sc,cy+ry*sc,Math.max(2,5*sc),0,Math.PI*2);
      ctx.fillStyle=p.isP?`rgba(255,68,68,${.4+sc*.3})`:`rgba(68,153,255,${.4+sc*.3})`;ctx.fill();
    });
    particles.forEach(p=>{p.x+=p.vx;p.y+=p.vy;if(p.x<0)p.x=w;if(p.x>w)p.x=0;if(p.y<0)p.y=h;if(p.y>h)p.y=0;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fillStyle=p.color+p.alpha+')';ctx.fill();});
    anim=requestAnimationFrame(draw);
  }draw();scenes[0]={dispose:()=>cancelAnimationFrame(anim)};
}

function genPos(Z,N){const A=Z+N,pos=[];const golden=(1+Math.sqrt(5))/2;for(let i=0;i<A;i++){const theta=Math.acos(1-2*(i+.5)/Math.max(A,1));const phi=2*Math.PI*i/golden;const r=.7+.25*(Math.random()*.6+.2);pos.push({x:r*Math.sin(theta)*Math.cos(phi),y:r*Math.sin(theta)*Math.sin(phi),z:r*Math.cos(theta),isP:i<Z});}return pos;}

function initNucleus3D(){
  const wrap=document.getElementById('nucleus3dWrap');if(!wrap||wrap.querySelector('canvas'))return;
  const key=document.getElementById('nucSelect').value;const d=ND[key];if(!d)return;
  const w=wrap.clientWidth,h=wrap.clientHeight;
  const scene=new THREE.Scene();scene.background=new THREE.Color(0x050512);scene.fog=new THREE.FogExp2(0x050512,.12);
  const camera=new THREE.PerspectiveCamera(50,w/h,.1,100);
  const scl=Math.max(.5,Math.min(1.4,(d.Z+d.N)**(1/3)*.3));camera.position.set(0,0,scl*3.5+1.2);
  const renderer=new THREE.WebGLRenderer({antialias:true});renderer.setSize(w,h);renderer.setPixelRatio(Math.min(devicePixelRatio,2));wrap.appendChild(renderer.domElement);
  const controls=new OrbitControls(camera,renderer.domElement);controls.enableDamping=true;controls.dampingFactor=.08;controls.autoRotate=true;controls.autoRotateSpeed=1.8;
  scene.add(new THREE.AmbientLight(0x445577,.7));
  const dl=new THREE.DirectionalLight(0xffffff,1);dl.position.set(5,5,5);scene.add(dl);
  const dl2=new THREE.DirectionalLight(0x4488ff,.35);dl2.position.set(-5,-3,-5);scene.add(dl2);
  const pos=genPos(d.Z,d.N);const meshes=[];
  pos.forEach(p=>{const geo=new THREE.SphereGeometry(.15*scl,24,24);const mat=new THREE.MeshPhysicalMaterial({color:p.isP?0xff4444:0x4499ff,metalness:.2,roughness:.3,clearcoat:.8,clearcoatRoughness:.2,emissive:p.isP?0x441111:0x112244,emissiveIntensity:.3});const m=new THREE.Mesh(geo,mat);m.position.set(p.x*scl,p.y*scl,p.z*scl);m.userData={by:p.y*scl,ph:Math.random()*Math.PI*2};scene.add(m);meshes.push(m);});
  scene.add(new THREE.Mesh(new THREE.SphereGeometry(scl,28,28),new THREE.MeshBasicMaterial({color:0x3366aa,transparent:true,opacity:.035,wireframe:true})));
  const sg=new THREE.BufferGeometry();const sp=new Float32Array(200*3);for(let i=0;i<200;i++){sp[i*3]=(Math.random()-.5)*25;sp[i*3+1]=(Math.random()-.5)*25;sp[i*3+2]=(Math.random()-.5)*25;}sg.setAttribute('position',new THREE.BufferAttribute(sp,3));scene.add(new THREE.Points(sg,new THREE.PointsMaterial({color:0x8899bb,size:.04})));
  const clock=new THREE.Clock();let anim;function loop(){anim=requestAnimationFrame(loop);const t=clock.getElapsedTime();meshes.forEach(m=>{m.position.y=m.userData.by+Math.sin(t*.8+m.userData.ph)*.018;});controls.update();renderer.render(scene,camera);}loop();
  scenes[1]={dispose:()=>{cancelAnimationFrame(anim);renderer.dispose();wrap.innerHTML='';}};
  window.updateNucleus3D=function(){onLeave(1);setTimeout(()=>onEnter(1),50);};
}

window.calcProps=function(){
  const key=document.getElementById('propSelect').value;const d=ND[key];if(!d)return;
  const Z=d.Z,N=d.N,A=Z+N;const r=R0*(A**(1/3)),V=(4/3)*Math.PI*r**3,m=1.66e-27*A,rho=m/V;
  const rows=[['Z',Z],['N',N],['A',A],['r',r.toExponential(3)+' m'],['V',V.toExponential(3)+' m³'],['m',m.toExponential(3)+' kg'],['&rho;','<b style="color:var(--accent)">'+rho.toExponential(3)+'</b> kg/m³']];
  let h='<div style="background:rgba(0,0,0,.3);border-radius:12px;padding:16px;border:1px solid rgba(68,153,255,.12)"><div style="color:var(--neutron);font-weight:700;margin-bottom:10px">نتائج '+key+':</div><table class="tbl">';
  rows.forEach(([l,v])=>{h+='<tr><td>'+l+'</td><td style="direction:ltr;text-align:left">'+v+'</td></tr>';});h+='</table></div>';
  document.getElementById('propResult').innerHTML=h;
};

function drawIsotopes(){
  [['iso12',6,6],['iso13',6,7],['iso14',6,8]].forEach(([id,Z,N])=>{
    const cv=document.getElementById(id);if(!cv)return;const ctx=cv.getContext('2d');const w=cv.width,h=cv.height;ctx.clearRect(0,0,w,h);
    const A=Z+N;const golden=(1+Math.sqrt(5))/2;const positions=[];
    for(let i=0;i<A;i++){const theta=Math.acos(1-2*(i+.5)/A);const phi=2*Math.PI*i/golden;const r=30;positions.push({x:r*Math.sin(theta)*Math.cos(phi),y:r*Math.sin(theta)*Math.sin(phi),isP:i<Z});}
    positions.sort((a,b)=>a.x-b.x);const cx=w/2,cy=h/2;
    ctx.beginPath();ctx.arc(cx,cy,42,0,Math.PI*2);ctx.strokeStyle='rgba(100,180,255,.12)';ctx.lineWidth=1;ctx.stroke();
    positions.forEach(p=>{ctx.beginPath();ctx.arc(cx+p.x,cy+p.y,8,0,Math.PI*2);const g=ctx.createRadialGradient(cx+p.x-2,cy+p.y-2,1,cx+p.x,cy+p.y,8);if(p.isP){g.addColorStop(0,'#ff8888');g.addColorStop(1,'#cc2222');}else{g.addColorStop(0,'#88bbff');g.addColorStop(1,'#2266cc');}ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='rgba(255,255,255,.15)';ctx.lineWidth=.5;ctx.stroke();});
  });
}

let forceState={coulomb:true,strong:true,net:false,dist:0};
window.toggleForce=function(type){
  forceState[type]=!forceState[type];
  const el=document.getElementById('tog'+type.charAt(0).toUpperCase()+type.slice(1));
  if(type==='coulomb')el.classList.toggle('on-red',forceState[type]);
  else if(type==='strong')el.classList.toggle('on',forceState[type]);
  else el.classList.toggle('on-gold',forceState[type]);
  drawForces();
};
window.updateForceSim=function(){
  forceState.dist=document.getElementById('forceSlider').value/100;
  document.getElementById('forceDist').textContent=(forceState.dist*8).toFixed(1)+' fm';
  drawForces();
};
function initForceSim(){const cv=document.getElementById('forceCanvas');if(!cv)return;cv.width=Math.min(700,cv.parentElement.clientWidth-20);cv.height=420;drawForces();}
function drawForces(){
  const cv=document.getElementById('forceCanvas');if(!cv)return;const ctx=cv.getContext('2d');const w=cv.width,h=cv.height;ctx.clearRect(0,0,w,h);const cx=w/2,cy=h/2;
  const base=[{x:0,y:-35,type:'p'},{x:30,y:18,type:'p'},{x:-30,y:18,type:'p'},{x:0,y:35,type:'n'},{x:40,y:-25,type:'n'},{x:-40,y:-25,type:'n'}];
  const nucs=base.map((n,i)=>{let x=n.x,y=n.y;if(i===0){const d=forceState.dist*150;x+=d;y-=d*.3;}return{x:cx+x,y:cy+y,type:n.type,idx:i};});
  function drawArrow(x1,y1,x2,y2,color,lw){const dx=x2-x1,dy=y2-y1,len=Math.sqrt(dx*dx+dy*dy);if(len<2)return;ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=lw;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();const a=Math.atan2(dy,dx);const hs=Math.min(8,len*.3);ctx.beginPath();ctx.moveTo(x2,y2);ctx.lineTo(x2-hs*Math.cos(a-.4),y2-hs*Math.sin(a-.4));ctx.lineTo(x2-hs*Math.cos(a+.4),y2-hs*Math.sin(a+.4));ctx.closePath();ctx.fill();}
  for(let i=0;i<nucs.length;i++){
    for(let j=0;j<nucs.length;j++){if(i===j)continue;
      const dx=nucs[j].x-nucs[i].x,dy=nucs[j].y-nucs[i].y,dist=Math.max(Math.sqrt(dx*dx+dy*dy),10);
      if(forceState.coulomb&&nucs[i].type==='p'&&nucs[j].type==='p'){const F=3000/(dist*dist);if(F>.3)drawArrow(nucs[i].x,nucs[i].y,nucs[i].x-F*dx/dist*3,nucs[i].y-F*dy/dist*3,'rgba(255,68,68,0.7)',2);}
      if(forceState.strong){const F=120*Math.exp(-dist/40);if(F>.3)drawArrow(nucs[i].x,nucs[i].y,nucs[i].x+F*dx/dist*3,nucs[i].y+F*dy/dist*3,`rgba(0,212,170,${Math.min(.6,F/30)})`,1.5);}
    }
    if(forceState.net){let nfx=0,nfy=0;for(let j=0;j<nucs.length;j++){if(i===j)continue;const dx=nucs[j].x-nucs[i].x,dy=nucs[j].y-nucs[i].y,dist=Math.max(Math.sqrt(dx*dx+dy*dy),10);let fx=0;if(nucs[i].type==='p'&&nucs[j].type==='p')fx=-3000/(dist*dist);fx+=120*Math.exp(-dist/40);nfx+=fx*dx/dist;nfy+=fx*dy/dist;}const nm=Math.sqrt(nfx*nfx+nfy*nfy);if(nm>.5)drawArrow(nucs[i].x,nucs[i].y,nucs[i].x+nfx*3,nucs[i].y+nfy*3,'rgba(240,160,48,0.9)',2.5);}
  }
  nucs.forEach(n=>{ctx.beginPath();ctx.arc(n.x,n.y,14,0,Math.PI*2);const g=ctx.createRadialGradient(n.x-3,n.y-3,2,n.x,n.y,14);if(n.type==='p'){g.addColorStop(0,'#ff9999');g.addColorStop(1,'#cc2222');}else{g.addColorStop(0,'#99ccff');g.addColorStop(1,'#2266cc');}ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='rgba(255,255,255,.2)';ctx.lineWidth=1;ctx.stroke();ctx.fillStyle='#fff';ctx.font='bold 10px Cairo';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(n.type==='p'?'p':'n',n.x,n.y);});
  if(forceState.dist>.05){ctx.setLineDash([4,4]);ctx.strokeStyle='rgba(240,160,48,.4)';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(nucs[0].x,nucs[0].y);ctx.stroke();ctx.setLineDash([]);const mx=(cx+nucs[0].x)/2,my=(cy+nucs[0].y)/2-12;ctx.fillStyle='rgba(240,160,48,.8)';ctx.font='bold 11px Cairo';ctx.textAlign='center';ctx.fillText((forceState.dist*8).toFixed(1)+' fm',mx,my);ctx.beginPath();ctx.arc(cx,cy,40,0,Math.PI*2);ctx.strokeStyle='rgba(0,212,170,.15)';ctx.lineWidth=1;ctx.setLineDash([3,3]);ctx.stroke();ctx.setLineDash([]);ctx.fillStyle='rgba(0,212,170,.3)';ctx.font='9px Cairo';ctx.fillText('نطاق القوة القوية (~3 fm)',cx,cy+54);}
  ctx.font='11px Cairo';ctx.textAlign='right';let ly=h-15;
  if(forceState.coulomb){ctx.fillStyle='rgba(255,68,68,.8)';ctx.fillText('■ تنافر كهربائي',w-20,ly);ly-=18;}
  if(forceState.strong){ctx.fillStyle='rgba(0,212,170,.8)';ctx.fillText('■ قوة نووية قوية',w-20,ly);ly-=18;}
  if(forceState.net){ctx.fillStyle='rgba(240,160,48,.8)';ctx.fillText('■ قوة صافية',w-20,ly);}
}

let stabilityRendered=false;
function renderStability(){
  if(stabilityRendered)return;stabilityRendered=true;
  const zs=STABLE.map(s=>s[0]),ns=STABLE.map(s=>s[1]),zu=UNSTABLE.map(u=>u[0]),nu=UNSTABLE.map(u=>u[1]);
  const maxV=Math.max(...zs,...ns)+10;const lineZ=Array.from({length:Math.floor(maxV/2)+1},(_,i)=>i*2);
  Plotly.newPlot('stabilityChart',[
    {x:zs,y:ns,mode:'markers',type:'scatter',name:'نوى مستقرة',marker:{color:'#50dc78',size:5,opacity:.8},hovertemplate:'Z=%{x}, N=%{y}<extra>مستقرة</extra>'},
    {x:zu,y:nu,mode:'markers',type:'scatter',name:'نوى غير مستقرة',marker:{color:'#e74c3c',size:6,symbol:'x',opacity:.7},hovertemplate:'Z=%{x}, N=%{y}<extra>غير مستقرة</extra>'},
    {x:lineZ,y:lineZ,mode:'lines',name:'N = Z',line:{color:'rgba(255,255,255,.2)',width:1.5,dash:'dash'},hoverinfo:'skip'}
  ],{
    plot_bgcolor:'#0a0a1a',paper_bgcolor:'#0a0a1a',font:{family:'Cairo',color:'#b8c8da',size:11},
    xaxis:{title:'Z (بروتونات)',gridcolor:'rgba(100,180,255,.06)',range:[0,maxV],dtick:10},
    yaxis:{title:'N (نيوترونات)',gridcolor:'rgba(100,180,255,.06)',range:[0,maxV+10],dtick:10},
    legend:{orientation:'h',yanchor:'bottom',y:1.05,xanchor:'center',x:.5,font:{size:10}},
    margin:{t:70,b:50,l:55,r:25},height:460,
    annotations:[{x:6,y:6,text:'12C',showarrow:true,arrowhead:0,ax:25,ay:-20,font:{color:'#64d8ff',size:10}},{x:26,y:30,text:'56Fe',showarrow:true,arrowhead:0,ax:25,ay:-20,font:{color:'#64d8ff',size:10}},{x:82,y:126,text:'208Pb',showarrow:true,arrowhead:0,ax:25,ay:-20,font:{color:'#64d8ff',size:10}},{x:92,y:146,text:'238U',showarrow:true,arrowhead:0,ax:25,ay:-20,font:{color:'#64d8ff',size:10}},{x:45,y:90,text:'نطاق الاستقرار',showarrow:false,font:{color:'rgba(80,220,120,.3)',size:14}}]
  },{responsive:true,displayModeBar:false});
}
window.updateNZ=function(){
  const z=+document.getElementById('zSlider').value,n=+document.getElementById('nSlider').value;
  document.getElementById('zVal').textContent=z;document.getElementById('nVal').textContent=n;
  const ratio=n/Math.max(z,1),expected=z<=20?1:1+(z-20)*.015,isStable=STABLE.some(s=>s[0]===z&&s[1]===n);
  document.getElementById('nzResult').innerHTML=`<div style="background:rgba(0,0,0,.3);border-radius:12px;padding:16px;border:1px solid rgba(0,212,170,.1)"><div style="color:var(--accent2);font-weight:700;margin-bottom:8px">تحليل النواة:</div><div style="font-size:.92rem"><span style="direction:ltr;display:inline-block">${z+n}<sub>${z}</sub>X</span><br><br>N/Z = ${n}/${z} = <b style="color:var(--accent)">${ratio.toFixed(3)}</b><br>النسبة المتوقعة &asymp; <b style="color:var(--muted)">${expected.toFixed(3)}</b><br><br>الحالة: <b style="color:${isStable?'var(--accent2)':'var(--proton)'};font-size:1.05rem">${isStable?'مستقرة ✓':'غير مستقرة ✗'}</b></div></div>`;
};
window.calcE=function(){
  const dm=parseFloat(document.getElementById('dmInput').value)||0;const eMev=dm*931.5;const eJ=dm*AMU_KG*9e16;
  document.getElementById('eResult').innerHTML=`<div class="formula" style="direction:ltr;text-align:left">E = ${dm.toFixed(6)} × 931.5 = <span class="hl">${eMev.toFixed(2)} MeV</span><br>E = ${eJ.toExponential(4)} J</div>`;
};
window.calcBE=function(){
  const key=document.getElementById('beSelect').value;const d=ND[key];if(!d)return;
  const Z=d.Z,N=d.N,A=Z+N,M=d.M;const dm=Z*MP+N*MN-M;const be=dm*931.5;const beA=be/A;
  const col=beA>8?'var(--accent2)':(beA>7?'var(--accent)':'var(--proton)');
  document.getElementById('beResult').innerHTML=`<div style="background:rgba(0,0,0,.3);border-radius:12px;padding:16px;border:1px solid rgba(0,212,170,.1);direction:ltr;text-align:left;font-size:.88rem"><div style="color:var(--accent2);font-weight:700;text-align:right;margin-bottom:10px;font-size:1rem">الحل التفصيلي لـ ${key}:</div><div style="padding:4px 0;border-bottom:1px solid rgba(100,180,255,.06)">&Delta;m = ${Z}×${MP} + ${N}×${MN} - ${M}</div><div style="padding:4px 0;border-bottom:1px solid rgba(100,180,255,.06)">&Delta;m = ${(Z*MP).toFixed(5)} + ${(N*MN).toFixed(5)} - ${M}</div><div style="padding:4px 0;border-bottom:1px solid rgba(100,180,255,.06);color:var(--accent)">&Delta;m = ${dm.toFixed(5)} amu</div><div style="padding:4px 0;border-bottom:1px solid rgba(100,180,255,.06)">BE = ${dm.toFixed(5)} × 931.5</div><div style="padding:5px 0;border-bottom:1px solid rgba(100,180,255,.06);color:var(--accent);font-size:1rem">BE = ${be.toFixed(2)} MeV</div><div style="padding:4px 0;border-bottom:1px solid rgba(100,180,255,.06)">BE/A = ${be.toFixed(2)} / ${A}</div><div style="padding:6px 0;color:${col};font-size:1.15rem;font-weight:800">BE/A = ${beA.toFixed(3)} MeV</div></div>`;
};
let beRendered=false;
function renderBECurve(){
  if(beRendered)return;beRendered=true;
  const aVals=BE_DATA.map(d=>d[0]),beVals=BE_DATA.map(d=>d[1]);
  Plotly.newPlot('beChart',[{x:aVals,y:beVals,mode:'lines+markers',type:'scatter',name:'BE/A',line:{color:'#64d8ff',width:3},marker:{color:'#64d8ff',size:4},hovertemplate:'A=%{x}, BE/A=%{y:.2f} MeV<extra></extra>',showlegend:false}],{
    plot_bgcolor:'#0a0a1a',paper_bgcolor:'#0a0a1a',font:{family:'Cairo',color:'#b8c8da',size:11},
    xaxis:{title:'العدد الكتلي (A)',gridcolor:'rgba(100,180,255,.06)',range:[0,260]},
    yaxis:{title:'BE/A (MeV)',gridcolor:'rgba(100,180,255,.06)',range:[0,10]},
    margin:{t:30,b:50,l:55,r:20},height:400,showlegend:false,
    shapes:[{type:'rect',x0:0,x1:30,y0:0,y1:10,fillcolor:'rgba(46,204,113,.06)',line:{color:'rgba(46,204,113,.2)',width:1,dash:'dash'}},{type:'rect',x0:150,x1:260,y0:0,y1:10,fillcolor:'rgba(231,76,60,.06)',line:{color:'rgba(231,76,60,.2)',width:1,dash:'dash'}}],
    annotations:[{x:15,y:3,text:'منطقة الاندماج<br>Fusion',showarrow:false,font:{color:'#2ecc71',size:10}},{x:205,y:7.2,text:'منطقة الانشطار<br>Fission',showarrow:false,font:{color:'#e74c3c',size:10}},{x:62,y:8.79,text:'62Ni: الذروة',showarrow:true,arrowhead:2,arrowcolor:'#f0c040',ax:45,ay:-35,font:{color:'#f0c040',size:10,family:'Cairo'}}]
  },{responsive:true,displayModeBar:false});
  const comps=[['2H','ديوتيريوم'],['56Fe','حديد-56'],['235U','يورانيوم-235']];let bh='';
  comps.forEach(([k,name])=>{const d=ND[k];const Z=d.Z,N=d.N,A=Z+N;const dm=Z*MP+N*MN-d.M;const beA=(dm*931.5)/A;const col=beA>8?'var(--accent2)':(beA>7?'var(--accent)':'var(--proton)');const pct=Math.max(5,(beA/9.5)*100);bh+=`<div style="text-align:center;padding:12px;background:rgba(0,0,0,.2);border-radius:10px;border:1px solid rgba(100,180,255,.08)"><div style="font-weight:700;color:var(--accent2);font-size:.9rem">${name}</div><div style="color:var(--accent);font-size:1.3rem;font-weight:800;margin:4px 0">${beA.toFixed(2)} MeV</div><div class="bar-wrap"><div class="bar-fill" style="width:${pct}%;background:${col}"></div></div></div>`;});
  document.getElementById('beBars').innerHTML=bh;
}
window.checkQuiz=function(el,correct){
  const opts=document.querySelectorAll('.quiz-option');opts.forEach(o=>{o.style.pointerEvents='none';});
  if(correct){el.classList.add('correct');document.getElementById('quizFeedback').innerHTML='<div class="keypoint"><p><b>أحسنت!</b> الحديد-56 له أعلى طاقة ربط لكل نيوكليون (8.79 MeV) مما يجعله الأكثر استقراراً.</p></div>';}
  else{el.classList.add('wrong');document.getElementById('quizFeedback').innerHTML='<div class="keypoint warn"><p><b>ليس تماماً.</b> تذكر: BE/A هو المقياس الحقيقي للاستقرار. الحديد-56 قريب من الذروة (8.79 MeV).</p></div>';opts[1].classList.add('correct');}
};
onEnter(0);
window.addEventListener('resize',()=>{if(cur===0&&scenes[0]){onLeave(0);onEnter(0);}});
</script>
</body>
</html>
"""

components.html(
    HTML_CONTENT,
    height=750,
    scrolling=False
)
