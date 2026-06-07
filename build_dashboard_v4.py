import json

with open('embedded_data_v4.txt') as f:
    DATA_JSON = f.read().strip()

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Primary Units Ingestion — Capacity & Performance Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<style>
:root{
  --bg:#0f1117;--surface:#1a1d27;--s2:#222535;--border:#2d3148;
  --text:#e8eaf0;--muted:#8b91a8;
  --accent:#4f7cff;--teal:#38d9a9;--red:#ff6b6b;--yellow:#ffd43b;
  --purple:#da77f2;--orange:#ff922b;--green:#20c997;--sky:#74c0fc;
  --gap:14px;--rad:12px;
}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.5;}
.wrap{max-width:1600px;margin:0 auto;padding:16px var(--gap);}

#filter-bar{position:sticky;top:0;z-index:100;background:rgba(15,17,23,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--border);padding:10px 20px;margin-bottom:var(--gap);}
.fb-row{display:flex;align-items:center;gap:12px;flex-wrap:wrap;}
.fb-label{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.7px;color:var(--muted);white-space:nowrap;}
.fb-pills{display:flex;gap:5px;flex-wrap:wrap;}
.pill-btn{font-size:11px;font-weight:600;padding:4px 10px;border-radius:20px;border:1px solid var(--border);background:transparent;color:var(--muted);cursor:pointer;transition:all .15s;white-space:nowrap;}
.pill-btn:hover{border-color:var(--accent);color:var(--text);}
.pill-btn.on{background:var(--accent);border-color:var(--accent);color:#fff;}
.pill-btn.member-on-0{background:#4f7cff;border-color:#4f7cff;color:#fff;}
.pill-btn.member-on-1{background:#38d9a9;border-color:#38d9a9;color:#000;}
.pill-btn.member-on-2{background:#ff6b6b;border-color:#ff6b6b;color:#fff;}
.pill-btn.member-on-3{background:#ffd43b;border-color:#ffd43b;color:#000;}
.pill-btn.member-on-4{background:#da77f2;border-color:#da77f2;color:#fff;}
.pill-btn.member-on-5{background:#ff922b;border-color:#ff922b;color:#fff;}
.pill-btn.member-on-6{background:#20c997;border-color:#20c997;color:#000;}
.fb-sep{width:1px;height:28px;background:var(--border);flex-shrink:0;}
.fb-quick{font-size:11px;font-weight:600;padding:3px 8px;border-radius:6px;border:1px solid var(--border);background:transparent;color:var(--muted);cursor:pointer;}
.fb-quick:hover{color:var(--text);border-color:var(--muted);}
#filter-summary{font-size:11px;color:var(--muted);margin-left:auto;white-space:nowrap;}

.hdr{background:linear-gradient(135deg,#1a1d27,#0d1225);border:1px solid var(--border);border-radius:var(--rad);padding:20px 24px;margin-bottom:var(--gap);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;}
.hdr h1{font-size:20px;font-weight:700;color:#fff;}
.hdr p{font-size:12px;color:var(--muted);margin-top:3px;}
.badge{background:var(--accent);color:#fff;font-size:10px;font-weight:700;padding:2px 8px;border-radius:20px;text-transform:uppercase;letter-spacing:.5px;margin-left:8px;}
.hdr-meta{display:flex;gap:20px;}
.hs .v{font-size:20px;font-weight:800;color:var(--teal);text-align:right;}
.hs .l{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;text-align:right;}

.kpi-row{display:grid;grid-template-columns:repeat(8,1fr);gap:var(--gap);margin-bottom:var(--gap);}
.kpi{background:var(--surface);border:1px solid var(--border);border-radius:var(--rad);padding:14px 16px;position:relative;overflow:hidden;}
.kpi::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--c,var(--accent));}
.kpi .l{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;margin-bottom:5px;}
.kpi .v{font-size:24px;font-weight:800;color:#fff;line-height:1;}
.kpi .s{font-size:11px;color:var(--muted);margin-top:5px;}
.kpi .p{font-size:10px;font-weight:600;padding:2px 6px;border-radius:8px;margin-top:5px;display:inline-block;}
.pb{background:rgba(79,124,255,.15);color:var(--accent);}
.pg{background:rgba(56,217,169,.15);color:var(--teal);}
.pr{background:rgba(255,107,107,.15);color:var(--red);}
.py{background:rgba(255,212,59,.15);color:var(--yellow);}

.g2{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap);margin-bottom:var(--gap);}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:var(--gap);margin-bottom:var(--gap);}
.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--rad);padding:18px 20px;}
.ct{font-size:12px;font-weight:700;color:var(--text);text-transform:uppercase;letter-spacing:.5px;margin-bottom:2px;display:flex;align-items:center;gap:7px;}
.ct .dot{width:7px;height:7px;border-radius:50%;background:var(--accent);flex-shrink:0;}
.cs{font-size:11px;color:var(--muted);margin-bottom:12px;}
.cw canvas{max-height:270px;}
.cw.t canvas{max-height:330px;}
.cw.xl canvas{max-height:400px;}
.cw.xxl canvas{max-height:480px;}
.sec{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:var(--muted);margin-bottom:10px;padding-bottom:7px;border-bottom:1px solid var(--border);}
.note{font-size:10px;color:var(--yellow);background:rgba(255,212,59,.07);border:1px solid rgba(255,212,59,.2);border-radius:5px;padding:5px 10px;margin-bottom:10px;}
.tw{overflow-x:auto;}
table{width:100%;border-collapse:collapse;font-size:12px;}
thead th{text-align:left;padding:8px 10px;border-bottom:1px solid var(--border);color:var(--muted);font-weight:600;font-size:10px;text-transform:uppercase;letter-spacing:.5px;white-space:nowrap;cursor:pointer;user-select:none;}
thead th:hover{color:var(--text);}
tbody td{padding:8px 10px;border-bottom:1px solid rgba(45,49,72,.4);white-space:nowrap;}
tbody tr:hover{background:var(--s2);}
tbody tr:last-child td{border-bottom:none;}
.rank{color:var(--muted);font-weight:700;}
.pill3{display:inline-block;padding:2px 7px;border-radius:8px;font-size:10px;font-weight:600;}
.pg3{background:rgba(56,217,169,.12);color:var(--teal);}
.pr3{background:rgba(255,107,107,.12);color:var(--red);}
.pb3{background:rgba(79,124,255,.12);color:var(--accent);}
.py3{background:rgba(255,212,59,.12);color:var(--yellow);}
.dl{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:8px;}
.di{display:flex;align-items:center;gap:6px;font-size:11px;}
.dd{width:8px;height:8px;border-radius:50%;flex-shrink:0;}

/* Capacity card */
.cap-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px;margin-top:12px;}
.cap-card{background:var(--s2);border:1px solid var(--border);border-radius:10px;padding:14px;text-align:center;}
.cap-name{font-size:11px;font-weight:700;margin-bottom:6px;}
.cap-bar{height:8px;border-radius:4px;background:rgba(139,145,168,.15);margin:6px 0;position:relative;overflow:hidden;}
.cap-fill{height:100%;border-radius:4px;transition:width .3s;}
.cap-pct{font-size:22px;font-weight:800;color:var(--teal);}
.cap-label{font-size:9px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;margin-top:2px;}
.cap-detail{font-size:10px;color:var(--muted);margin-top:6px;line-height:1.6;}

.footer{text-align:center;padding:16px;font-size:11px;color:var(--muted);border-top:1px solid var(--border);margin-top:var(--gap);}
@media(max-width:1200px){.kpi-row{grid-template-columns:repeat(4,1fr);}.g2,.g3{grid-template-columns:1fr;}}
@media(max-width:768px){.kpi-row{grid-template-columns:repeat(2,1fr);}}
</style>
</head>
<body>

<div id="filter-bar">
  <div class="fb-row">
    <span class="fb-label">Month</span>
    <div class="fb-pills" id="pills-month"></div>
    <button class="fb-quick" onclick="selAll('month')">All</button>
    <button class="fb-quick" onclick="selNone('month')">None</button>
    <div class="fb-sep"></div>
    <span class="fb-label">Member</span>
    <div class="fb-pills" id="pills-member"></div>
    <button class="fb-quick" onclick="selAll('member')">All</button>
    <button class="fb-quick" onclick="selNone('member')">None</button>
    <span id="filter-summary"></span>
  </div>
</div>

<div class="wrap">

<div class="hdr">
  <div>
    <h1>Primary Units Ingestion <span class="badge">IMS</span> <span class="badge" style="background:var(--teal);color:#000;">CAPACITY</span></h1>
    <p>Team Capacity & Performance Dashboard &bull; Sep 2025 – May 2026 &bull; All counts are UNIQUE (distinct values)</p>
  </div>
  <div class="hdr-meta">
    <div class="hs"><div class="v" id="hdr-sheets"></div><div class="l">Sheets</div></div>
    <div class="hs"><div class="v" id="hdr-units"></div><div class="l">Unit Updates</div></div>
    <div class="hs"><div class="v" id="hdr-projects"></div><div class="l">Unique Projects</div></div>
    <div class="hs"><div class="v" id="hdr-members"></div><div class="l">Members</div></div>
  </div>
</div>

<div class="kpi-row">
  <div class="kpi" style="--c:var(--accent)"><div class="l">Sheets</div><div class="v" id="k-sheets"></div><div class="s">developer sheets</div><div class="p pb" id="k-spw"></div></div>
  <div class="kpi" style="--c:var(--teal)"><div class="l">Unit Updates</div><div class="v" id="k-units"></div><div class="s">total unit updates</div><div class="p pg" id="k-ups"></div></div>
  <div class="kpi" style="--c:var(--orange)"><div class="l">Active Hours</div><div class="v" id="k-hrs"></div><div class="s">platform active time</div><div class="p py" id="k-hpw"></div></div>
  <div class="kpi" style="--c:var(--sky)"><div class="l">Total Hours</div><div class="v" id="k-total-hrs"></div><div class="s">session window</div><div class="p pb" id="k-util"></div></div>
  <div class="kpi" style="--c:var(--purple)"><div class="l">Unique Projects</div><div class="v" id="k-proj"></div><div class="s">distinct main projects</div><div class="p pb" id="k-ppw"></div></div>
  <div class="kpi" style="--c:var(--green)"><div class="l">Unique Phases</div><div class="v" id="k-phases"></div><div class="s">distinct project phases</div><div class="p pg" id="k-phw"></div></div>
  <div class="kpi" style="--c:var(--yellow)"><div class="l">Unique Developers</div><div class="v" id="k-devs"></div><div class="s">distinct dev partners</div><div class="p py" id="k-dpw"></div></div>
  <div class="kpi" style="--c:var(--red)"><div class="l">Avg Hrs / Sheet</div><div class="v" id="k-mps"></div><div class="s">active processing time</div><div class="p pr" id="k-mps2"></div></div>
</div>

<!-- ═══════ CAPACITY & DAILY TIME ═══════ -->
<div class="sec">Capacity & Daily Time Analysis (Hours)</div>

<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--teal)"></span>Avg Daily Active vs Total Time per Member</div>
    <div class="cs">Hours per active working day — Active = actual work · Total = full session window · Gap = idle/wait time</div>
    <div class="cw t"><canvas id="c-daily-avg"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--orange)"></span>Team Avg Daily Time — Week over Week</div>
    <div class="cs">Team-wide average daily active & total hours per active day, each week</div>
    <div class="cw t"><canvas id="c-wow-team"></canvas></div>
  </div>
</div>

<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--accent)"></span>Avg Daily Active Hours per Member — Week over Week</div>
  <div class="cs">Each member's average daily active hours per week — the core capacity utilization metric</div>
  <div class="cw xxl"><canvas id="c-wow-member-active"></canvas></div>
</div>

<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--purple)"></span>Avg Daily Total Hours per Member — Week over Week</div>
  <div class="cs">Each member's average daily total (session) hours per week — includes idle/wait time on platform</div>
  <div class="cw xxl"><canvas id="c-wow-member-total"></canvas></div>
</div>

<!-- ═══════ CAPACITY HEADROOM ═══════ -->
<div class="sec">Capacity Headroom — How Much More Can Each Member Handle?</div>
<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--teal)"></span>Load Increase Potential by Member</div>
  <div class="cs">Based on platform time headroom (vs 8-hr day), best-performer throughput gap, and product efficiency gains. Higher % = more room to grow.</div>
  <div id="cap-container" class="cap-grid"></div>
</div>
<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--orange)"></span>Capacity Headroom Summary</div>
  <div class="cs">Comparison of current vs potential capacity across all members</div>
  <div class="cw t"><canvas id="c-capacity"></canvas></div>
</div>

<!-- ═══════ WEEKLY WORKLOAD ═══════ -->
<div class="sec">Weekly Workload — Unique Counts</div>

<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--purple)"></span>Weekly Unique Projects & Phases</div>
    <div class="cs">Distinct main projects (bars) and phases (line) updated each week</div>
    <div class="cw t"><canvas id="c-wk-proj"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--teal)"></span>Weekly Unique Units Ingested</div>
    <div class="cs">Distinct detailed_property_ids per week — available Mar 2026 onward only</div>
    <div class="note">Unique unit data available from Mar 2026 only (attachment IDs 70586+)</div>
    <div class="cw t"><canvas id="c-wk-uniq-units"></canvas></div>
  </div>
</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--yellow)"></span>Weekly Unique Developers Served</div>
    <div class="cs">Distinct developer partners per member per week (summed for team view)</div>
    <div class="cw t"><canvas id="c-wk-devs"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--orange)"></span>Weekly Sheets & Active Hours</div>
    <div class="cs">Team weekly cadence — bars = sheets, line = active hours</div>
    <div class="cw t"><canvas id="c-weekly-team"></canvas></div>
  </div>
</div>

<!-- ═══════ MEMBER WEEKLY ═══════ -->
<div class="sec">Member Weekly Breakdown — Unique Counts</div>

<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--accent)"></span>Weekly Unique Projects per Member</div>
    <div class="cs">Distinct main projects each member worked on per week</div>
    <div class="cw xxl"><canvas id="c-wk-proj-member"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--green)"></span>Weekly Unique Units per Member</div>
    <div class="cs">Distinct detailed_property_ids per member per week (Mar 2026+ only)</div>
    <div class="note">Unique unit data available from Mar 2026 only</div>
    <div class="cw xxl"><canvas id="c-wk-uniq-units-member"></canvas></div>
  </div>
</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--red)"></span>Weekly Unique Developers per Member</div>
    <div class="cs">Distinct developer partners each member worked with per week</div>
    <div class="cw xxl"><canvas id="c-wk-devs-member"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--sky)"></span>Weekly Active Hours per Member</div>
    <div class="cs">Active hours per member per week</div>
    <div class="cw xxl"><canvas id="c-weekly-member"></canvas></div>
  </div>
</div>

<!-- ═══════ VOLUME ═══════ -->
<div class="sec">Volume & Growth Trends</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot"></span>Monthly Sheet Volume</div>
    <div class="cs">Total sheets processed per month</div>
    <div class="cw"><canvas id="c-msheets"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--teal)"></span>Unit Updates vs Unique Properties</div>
    <div class="cs">Total unit updates vs distinct property IDs (Mar–May 26 only)</div>
    <div class="note">Unique property IDs available from Mar 2026 only</div>
    <div class="cw t"><canvas id="c-unique"></canvas></div>
  </div>
</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--red)"></span>Unit Status by Month</div>
    <div class="cs">New · Modified · Unmodified · Missing · Returned — stacked per month</div>
    <div class="cw t"><canvas id="c-status"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--purple)"></span>Unit Status Distribution</div>
    <div class="cs">Overall composition for selected filter</div>
    <div style="max-width:200px;max-height:200px;margin:0 auto 8px;"><canvas id="c-donut"></canvas></div>
    <div class="dl" id="donut-legend"></div>
  </div>
</div>

<div class="sec">Team Performance & Load Distribution</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--yellow)"></span>Monthly Sheets per Member</div>
    <div class="cs">Stacked sheet volume by member per month</div>
    <div class="cw t"><canvas id="c-m-sheets"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--orange)"></span>Monthly Unit Updates per Member</div>
    <div class="cs">Unit updates by member per month</div>
    <div class="cw t"><canvas id="c-m-units"></canvas></div>
  </div>
</div>

<!-- WORKFLOW -->
<div class="sec">Workflow Stage Time — Where Product Can Reduce Ingestion Time</div>
<div class="g2">
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--red)"></span>Total Hours per Stage</div>
    <div class="cs">Cumulative hours across 11 stages — biggest bars = biggest product improvement opportunities</div>
    <div class="cw t"><canvas id="c-stages-total"></canvas></div>
  </div>
  <div class="card">
    <div class="ct"><span class="dot" style="background:var(--purple)"></span>Stage Time Trend (Top 6)</div>
    <div class="cs">Monthly evolution per stage</div>
    <div class="cw t"><canvas id="c-stages-trend"></canvas></div>
  </div>
</div>

<div class="sec">Working Patterns</div>
<div class="g2">
  <div class="card"><div class="ct"><span class="dot" style="background:var(--purple)"></span>Activity by Day of Week</div><div class="cs">Sheet submissions by weekday</div><div class="cw"><canvas id="c-dow"></canvas></div></div>
  <div class="card"><div class="ct"><span class="dot" style="background:var(--orange)"></span>Activity by Hour of Day</div><div class="cs">When the team submits sheets</div><div class="cw"><canvas id="c-hod"></canvas></div></div>
</div>

<div class="sec">Developer Portfolio & Complexity</div>
<div class="g2">
  <div class="card"><div class="ct"><span class="dot" style="background:var(--green)"></span>Top 20 Developers by Unit Updates</div><div class="cs">Developer partners ranked by unit updates</div><div class="cw xl"><canvas id="c-devtop"></canvas></div></div>
  <div class="card"><div class="ct"><span class="dot" style="background:var(--accent)"></span>Sheet Complexity Distribution</div><div class="cs">Projects/phases per sheet</div><div class="cw"><canvas id="c-cplx"></canvas></div></div>
</div>

<!-- ═══════ TABLES ═══════ -->
<div class="sec">Team Member Capacity Scorecard</div>
<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--yellow)"></span>Individual Contributor Capacity</div>
  <div class="cs">All counts are UNIQUE (distinct values) &bull; Click headers to sort &bull; * Unique units Mar–May 26 only</div>
  <div class="tw">
    <table id="t-members"><thead><tr>
      <th onclick="sM(0)">#</th>
      <th onclick="sM(1)">Member</th>
      <th onclick="sM(2)">Sheets</th>
      <th onclick="sM(3)">Unit Updates</th>
      <th onclick="sM(4)">Unique Units*</th>
      <th onclick="sM(5)">Unique Projects</th>
      <th onclick="sM(6)">Unique Phases</th>
      <th onclick="sM(7)">Unique Devs</th>
      <th onclick="sM(8)">Active Days</th>
      <th onclick="sM(9)">Avg Active Hrs/Day</th>
      <th onclick="sM(10)">Avg Total Hrs/Day</th>
      <th onclick="sM(11)">Utilization %</th>
      <th onclick="sM(12)">Avg Sheets/Day</th>
      <th onclick="sM(13)">Headroom %</th>
    </tr></thead><tbody id="tb-members"></tbody></table>
  </div>
</div>

<div class="sec">Developer Partners</div>
<div class="card" style="margin-bottom:var(--gap)">
  <div class="ct"><span class="dot" style="background:var(--red)"></span>Developer Ingestion Load</div>
  <div class="cs">Top 30 &bull; Unique Units = distinct detailed_property_ids (Mar–May 26 only) &bull; Click headers to sort</div>
  <div class="tw">
    <table id="t-devs"><thead><tr>
      <th onclick="sD(0)">#</th>
      <th onclick="sD(1)">Developer</th>
      <th onclick="sD(2)">Sheets</th>
      <th onclick="sD(3)">Unit Updates</th>
      <th onclick="sD(4)">Unique Units*</th>
      <th onclick="sD(5)">% of Total</th>
      <th onclick="sD(6)">Updates/Sheet</th>
    </tr></thead><tbody id="tb-devs"></tbody></table>
  </div>
</div>

<div class="footer">Primary Units Ingestion Team &bull; IMS Capacity Dashboard &bull; Sep 2025 – May 2026 &bull; All counts are UNIQUE unless noted</div>
</div>

<script>
const D = """ + DATA_JSON + r""";

const MC = ['#4f7cff','#38d9a9','#ff6b6b','#ffd43b','#da77f2','#ff922b','#20c997'];
const NM = D.months.length;
const NW = D.week_labels.length;
const MAX_DAILY_HRS = 8;

let SEL_M = new Set(D.months.map((_,i)=>i));
let SEL_U = new Set(D.members);

function buildPills(){
  const pm=document.getElementById('pills-month');
  D.months.forEach((m,i)=>{const b=document.createElement('button');b.className='pill-btn on';b.textContent=m;b.dataset.i=i;b.onclick=()=>{SEL_M.has(i)?SEL_M.delete(i):SEL_M.add(i);b.classList.toggle('on',SEL_M.has(i));refresh();};pm.appendChild(b);});
  const pu=document.getElementById('pills-member');
  D.members.forEach((u,i)=>{const b=document.createElement('button');b.className=`pill-btn member-on-${i}`;b.textContent=u;b.dataset.u=u;b.onclick=()=>{SEL_U.has(u)?SEL_U.delete(u):SEL_U.add(u);b.classList.toggle(`member-on-${i}`,SEL_U.has(u));if(!SEL_U.has(u))b.classList.add('pill-btn-off');else b.classList.remove('pill-btn-off');refresh();};pu.appendChild(b);});
}
window.selAll=function(t){if(t==='month'){SEL_M=new Set(D.months.map((_,i)=>i));document.querySelectorAll('#pills-month .pill-btn').forEach(b=>b.classList.add('on'));}else{SEL_U=new Set(D.members);D.members.forEach((u,i)=>{const b=document.querySelector(`#pills-member .pill-btn[data-u="${u}"]`);if(b)b.className=`pill-btn member-on-${i}`;});}refresh();};
window.selNone=function(t){if(t==='month'){SEL_M=new Set();document.querySelectorAll('#pills-month .pill-btn').forEach(b=>b.classList.remove('on'));}else{SEL_U=new Set();document.querySelectorAll('#pills-member .pill-btn').forEach(b=>b.className='pill-btn');}refresh();};
function updateSummary(){const ms=SEL_M.size===NM?'All months':`${SEL_M.size} month${SEL_M.size!==1?'s':''}`;const us=SEL_U.size===D.members.length?'All members':`${SEL_U.size} member${SEL_U.size!==1?'s':''}`;document.getElementById('filter-summary').textContent=`Showing: ${ms} · ${us}`;}

function fMM(){return D.mm_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fMW(){return D.mw_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fDOW(){return D.mdow_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fHOD(){return D.mhod_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fDEV(){return D.dev_mm_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fCPLX(){return D.cplx_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}
function fUNIQ(){return D.uniq_rows.filter(r=>SEL_M.has(r.month_idx)&&SEL_U.has(r.member));}

function sumF(rows,f){return rows.reduce((a,r)=>a+(r[f]||0),0);}
function byMonth(rows,f){const o=new Array(NM).fill(0);rows.forEach(r=>{if(r.month_idx>=0&&r.month_idx<NM)o[r.month_idx]+=(r[f]||0);});return o;}
function byMM(rows,f){const active=D.members.filter(u=>SEL_U.has(u));const o={};active.forEach(u=>{o[u]=new Array(NM).fill(0);});rows.forEach(r=>{if(o[r.member]&&r.month_idx>=0)o[r.member][r.month_idx]+=(r[f]||0);});return active.map(u=>o[u]);}
function byWeek(rows,f){const o=new Array(NW).fill(0);rows.forEach(r=>{if(r.week_idx>=0&&r.week_idx<NW)o[r.week_idx]+=(r[f]||0);});return o;}
function byWeekMember(rows,f){const o={};D.members.forEach(u=>{o[u]=new Array(NW).fill(0);});rows.forEach(r=>{if(o[r.member]&&r.week_idx>=0)o[r.member][r.week_idx]+=(r[f]||0);});return o;}
function stageByMonth(rows,lbl){const o=new Array(NM).fill(0);rows.forEach(r=>{if(r.month_idx>=0)o[r.month_idx]+=(r.stages[lbl]||0)/60;});return o;}
function stageTotals(rows){const o={};D.stage_labels.forEach(l=>o[l]=0);rows.forEach(r=>{D.stage_labels.forEach(l=>{o[l]+=(r.stages[l]||0)/60;});});return o;}

function memberAggs(mm,uniq){
  const active=D.members.filter(u=>SEL_U.has(u));
  return active.map(u=>{
    const rows=mm.filter(r=>r.member===u);
    const sheets=sumF(rows,'sheets');
    const units=sumF(rows,'unit_updates');
    const act=sumF(rows,'active_min');
    const ent=sumF(rows,'entry_min');
    const days=rows.reduce((a,r)=>a+(r.active_days||0),0);
    const projs=sumF(rows,'unique_projects');
    const phases=sumF(rows,'unique_phases');
    const devs=sumF(rows,'unique_devs');
    const urows=uniq.filter(r=>r.member===u);
    const uTotal=urows.reduce((a,r)=>a+(r.total||0),0);
    const avgActHrs=days>0?act/days/60:0;
    const avgTotHrs=days>0?ent/days/60:0;
    const util=ent>0?act/ent*100:0;
    const headroom=avgTotHrs>0?Math.max(0,(MAX_DAILY_HRS-avgTotHrs)/avgTotHrs*100):0;
    return {name:u,sheets,units,active_hrs:+(act/60).toFixed(1),total_hrs:+(ent/60).toFixed(1),
      active_days:days,avg_act_hrs:+avgActHrs.toFixed(2),avg_tot_hrs:+avgTotHrs.toFixed(2),
      avg_daily_sheets:days>0?+(sheets/days).toFixed(2):0,
      unique_units:uTotal,unique_projects:projs,unique_phases:phases,unique_devs:devs,
      utilization:+util.toFixed(1),headroom:+headroom.toFixed(0)};
  });
}

function fmt(n,d){if(d===undefined)d=0;if(n>=1e6)return(n/1e6).toFixed(1)+'M';if(n>=1e3)return(n/1e3).toFixed(1)+'K';return Number(n).toLocaleString(undefined,{maximumFractionDigits:d});}
function kFmt(v){return v>=1000?Math.round(v/1000)+'K':v;}
function ctx(id){return document.getElementById(id).getContext('2d');}

const BS={x:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10}}},y:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10}}}};
const BL={labels:{color:'#8b91a8',usePointStyle:true,padding:12,font:{size:10}}};
const NL={display:false};
const WT={color:'#8b91a8',font:{size:9},maxTicksLimit:18,maxRotation:45};

const CH={};

function initCharts(){

  // ── Capacity: Daily avg (horizontal bar, HOURS) ──
  CH.dailyAvg=new Chart(ctx('c-daily-avg'),{type:'bar',
    data:{labels:[],datasets:[
      {label:'Avg Active Hrs/Day',data:[],backgroundColor:MC.map(c=>c+'cc'),borderColor:MC,borderWidth:1,borderRadius:4},
      {label:'Avg Total Hrs/Day',data:[],backgroundColor:'rgba(139,145,168,.18)',borderColor:'#8b91a8',borderWidth:1,borderRadius:4}
    ]},
    options:{responsive:true,maintainAspectRatio:false,indexAxis:'y',
      plugins:{legend:BL,tooltip:{callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.x.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10}},title:{display:true,text:'Hours per active day',color:'#8b91a8',font:{size:10}}},y:{grid:{display:false},ticks:{color:'#e8eaf0',font:{size:11,weight:'600'}}}}}
  });

  // ── Capacity: Team WoW (dual line, HOURS) ──
  CH.wowTeam=new Chart(ctx('c-wow-team'),{type:'line',
    data:{labels:D.week_labels,datasets:[
      {label:'Avg Active Hrs/Day',data:new Array(NW).fill(0),borderColor:'#38d9a9',backgroundColor:'#38d9a918',borderWidth:2.5,pointRadius:2,pointHoverRadius:5,tension:.3,fill:true},
      {label:'Avg Total Hrs/Day',data:new Array(NW).fill(0),borderColor:'#8b91a8',backgroundColor:'#8b91a810',borderWidth:2,pointRadius:1,pointHoverRadius:4,tension:.3,fill:true,borderDash:[5,3]}
    ]},
    options:{responsive:true,maintainAspectRatio:false,
      plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10},callback:v=>v.toFixed(1)+' hrs'},title:{display:true,text:'Hours per active day',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Capacity: WoW active per member (HOURS) ──
  CH.wowAct=new Chart(ctx('c-wow-member-active'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false}))},
    options:{responsive:true,maintainAspectRatio:false,
      plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10},callback:v=>v.toFixed(1)+' hrs'},title:{display:true,text:'Avg Active Hrs/Day',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Capacity: WoW total per member (HOURS, dashed) ──
  CH.wowTot=new Chart(ctx('c-wow-member-total'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false,borderDash:[4,2]}))},
    options:{responsive:true,maintainAspectRatio:false,
      plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10},callback:v=>v.toFixed(1)+' hrs'},title:{display:true,text:'Avg Total Hrs/Day',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Capacity headroom bar chart ──
  CH.capacity=new Chart(ctx('c-capacity'),{type:'bar',
    data:{labels:[],datasets:[
      {label:'Current Avg Total Hrs/Day',data:[],backgroundColor:'#4f7cff88',borderColor:'#4f7cff',borderWidth:1,borderRadius:4},
      {label:'Headroom to 8 Hrs',data:[],backgroundColor:'#38d9a944',borderColor:'#38d9a9',borderWidth:1,borderRadius:4,borderDash:[3,2]}
    ]},
    options:{responsive:true,maintainAspectRatio:false,indexAxis:'y',
      plugins:{legend:BL,tooltip:{callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.x.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10}},stacked:true,max:9,title:{display:true,text:'Hours per day',color:'#8b91a8',font:{size:10}}},y:{grid:{display:false},ticks:{color:'#e8eaf0',font:{size:11,weight:'600'}},stacked:true}}}
  });

  // ── Weekly: projects & phases ──
  CH.wkProj=new Chart(ctx('c-wk-proj'),{type:'bar',
    data:{labels:D.week_labels,datasets:[
      {type:'bar',label:'Unique Projects',data:new Array(NW).fill(0),backgroundColor:'#da77f255',borderColor:'#da77f2',borderWidth:1,yAxisID:'yP'},
      {type:'line',label:'Unique Phases',data:new Array(NW).fill(0),borderColor:'#38d9a9',backgroundColor:'#38d9a915',borderWidth:2,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false,yAxisID:'yPh'}
    ]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},yP:{position:'left',grid:{color:'#2d3148'},ticks:{color:'#da77f2',font:{size:10}},title:{display:true,text:'Projects',color:'#da77f2',font:{size:10}}},yPh:{position:'right',grid:{display:false},ticks:{color:'#38d9a9',font:{size:10}},title:{display:true,text:'Phases',color:'#38d9a9',font:{size:10}}}}}
  });

  // ── Weekly: unique units ──
  CH.wkUniq=new Chart(ctx('c-wk-uniq-units'),{type:'bar',
    data:{labels:D.week_labels,datasets:[{label:'Unique Units',data:new Array(NW).fill(0),backgroundColor:'#38d9a955',borderColor:'#38d9a9',borderWidth:1,borderRadius:3}]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL,tooltip:{callbacks:{label:c=>' '+c.parsed.y.toLocaleString()+' unique units'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{...BS.y,ticks:{...BS.y.ticks,callback:kFmt}}}}
  });

  // ── Weekly: devs ──
  CH.wkDevs=new Chart(ctx('c-wk-devs'),{type:'bar',
    data:{labels:D.week_labels,datasets:[{label:'Unique Developers',data:new Array(NW).fill(0),backgroundColor:'#ffd43b55',borderColor:'#ffd43b',borderWidth:1,borderRadius:3}]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL,tooltip:{callbacks:{label:c=>' '+c.parsed.y+' developers'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:BS.y}}
  });

  // ── Weekly: sheets + hours ──
  CH.wkTeam=new Chart(ctx('c-weekly-team'),{type:'bar',
    data:{labels:D.week_labels,datasets:[
      {type:'bar',label:'Sheets/Week',data:new Array(NW).fill(0),backgroundColor:'#4f7cff55',borderColor:'#4f7cff',borderWidth:1,yAxisID:'yS'},
      {type:'line',label:'Active Hrs/Week',data:new Array(NW).fill(0),borderColor:'#38d9a9',backgroundColor:'#38d9a915',borderWidth:2,pointRadius:0,pointHoverRadius:4,tension:.3,fill:true,yAxisID:'yH'}
    ]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},yS:{position:'left',grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10}},title:{display:true,text:'Sheets',color:'#8b91a8',font:{size:10}}},yH:{position:'right',grid:{display:false},ticks:{color:'#38d9a9',font:{size:10}},title:{display:true,text:'Active Hrs',color:'#38d9a9',font:{size:10}}}}}
  });

  // ── Member weekly: projects ──
  CH.wkProjM=new Chart(ctx('c-wk-proj-member'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false}))},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{...BS.y,title:{display:true,text:'Unique Projects',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Member weekly: unique units ──
  CH.wkUniqM=new Chart(ctx('c-wk-uniq-units-member'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false}))},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toLocaleString()+' units'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{...BS.y,ticks:{...BS.y.ticks,callback:kFmt},title:{display:true,text:'Unique Units',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Member weekly: devs ──
  CH.wkDevsM=new Chart(ctx('c-wk-devs-member'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false}))},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{...BS.y,title:{display:true,text:'Unique Developers',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Member weekly: active hours ──
  CH.wkHrsM=new Chart(ctx('c-weekly-member'),{type:'line',
    data:{labels:D.week_labels,datasets:D.members.map((u,i)=>({label:u,data:new Array(NW).fill(0),borderColor:MC[i],backgroundColor:MC[i]+'15',borderWidth:1.5,pointRadius:0,pointHoverRadius:4,tension:.3,fill:false}))},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toFixed(1)+' hrs'}}},
      scales:{x:{grid:{color:'#2d3148'},ticks:WT},y:{...BS.y,ticks:{...BS.y.ticks,callback:v=>v+' hrs'},title:{display:true,text:'Active Hours',color:'#8b91a8',font:{size:10}}}}}
  });

  // ── Volume: monthly sheets ──
  CH.msheets=new Chart(ctx('c-msheets'),{type:'bar',data:{labels:D.months,datasets:[{label:'Sheets',data:new Array(NM).fill(0),backgroundColor:'#4f7cffcc',borderColor:'#4f7cff',borderWidth:1,borderRadius:5}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL},scales:{...BS,y:{...BS.y,ticks:{...BS.y.ticks,callback:kFmt}}}}});

  // ── Volume: unique vs total ──
  CH.unique=new Chart(ctx('c-unique'),{type:'bar',
    data:{labels:D.months,datasets:[
      {label:'Unit Updates',data:new Array(NM).fill(0),backgroundColor:'#4f7cff88',borderColor:'#4f7cff',borderWidth:1,borderRadius:4},
      {label:'Unique Properties (Mar+)',data:new Array(NM).fill(0),backgroundColor:'#38d9a9cc',borderColor:'#38d9a9',borderWidth:1,borderRadius:4}
    ]},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL},scales:{...BS,y:{...BS.y,ticks:{...BS.y.ticks,callback:kFmt}}}}
  });

  // ── Status stacked ──
  const sDs=[{label:'New',key:'new',color:'#38d9a9'},{label:'Modified',key:'mod',color:'#ffd43b'},{label:'Missing',key:'miss',color:'#ff6b6b'},{label:'Returned',key:'ret',color:'#4f7cff'},{label:'Unmodified',key:'unmod',color:'#888ea8'}];
  CH.status=new Chart(ctx('c-status'),{type:'bar',
    data:{labels:D.months,datasets:sDs.map(s=>({label:s.label,data:new Array(NM).fill(0),backgroundColor:s.color+'cc'}))},
    options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL},scales:{...BS,x:{...BS.x,stacked:true},y:{...BS.y,stacked:true,ticks:{...BS.y.ticks,callback:kFmt}}}}
  });CH._sDs=sDs;

  // ── Donut ──
  const DOT={labels:['Unmodified','Modified','New','Missing','Returned'],colors:['#888ea8','#ffd43b','#38d9a9','#ff6b6b','#4f7cff']};
  CH.donut=new Chart(ctx('c-donut'),{type:'doughnut',data:{labels:DOT.labels,datasets:[{data:new Array(5).fill(0),backgroundColor:DOT.colors.map(c=>c+'cc'),borderColor:DOT.colors,borderWidth:2}]},options:{responsive:true,maintainAspectRatio:false,cutout:'62%',plugins:{legend:{display:false}}}});
  CH._dot=DOT;const dlg=document.getElementById('donut-legend');DOT.labels.forEach((l,i)=>{dlg.innerHTML+=`<div class="di"><span class="dd" style="background:${DOT.colors[i]}"></span><span>${l}</span></div>`;});

  // ── Member monthly stacked ──
  CH.mSheets=new Chart(ctx('c-m-sheets'),{type:'bar',data:{labels:D.months,datasets:D.members.map((u,i)=>({label:u,data:new Array(NM).fill(0),backgroundColor:MC[i]+'cc',borderRadius:0}))},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL},scales:{...BS,x:{...BS.x,stacked:true},y:{...BS.y,stacked:true}}}});
  CH.mUnits=new Chart(ctx('c-m-units'),{type:'bar',data:{labels:D.months,datasets:D.members.map((u,i)=>({label:u,data:new Array(NM).fill(0),backgroundColor:MC[i]+'cc',borderRadius:0}))},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL},scales:{...BS,x:{...BS.x,stacked:true},y:{...BS.y,stacked:true,ticks:{...BS.y.ticks,callback:kFmt}}}}});

  // ── Workflow stages ──
  CH.stTotal=new Chart(ctx('c-stages-total'),{type:'bar',data:{labels:D.stage_labels,datasets:[{label:'Hours',data:new Array(D.stage_labels.length).fill(0),backgroundColor:D.stage_labels.map((_,i)=>MC[i%MC.length]+'cc'),borderColor:D.stage_labels.map((_,i)=>MC[i%MC.length]),borderWidth:1,borderRadius:4}]},options:{responsive:true,maintainAspectRatio:false,indexAxis:'y',plugins:{legend:NL,tooltip:{callbacks:{label:c=>' '+c.parsed.x.toFixed(0)+' hrs'}}},scales:{x:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10},callback:kFmt}},y:{grid:{display:false},ticks:{color:'#e8eaf0',font:{size:10}}}}}});
  const SC=['#ff6b6b','#ffd43b','#da77f2','#ff922b','#38d9a9','#4f7cff'];
  CH.stTrend=new Chart(ctx('c-stages-trend'),{type:'line',data:{labels:D.months,datasets:D.stage_labels.slice(0,6).map((l,i)=>({label:l,data:new Array(NM).fill(0),borderColor:SC[i],backgroundColor:SC[i]+'18',borderWidth:2,pointRadius:2,pointHoverRadius:5,tension:.3,fill:false}))},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:BL,tooltip:{mode:'index',intersect:false,callbacks:{label:c=>' '+c.dataset.label+': '+c.parsed.y.toFixed(0)+' hrs'}}},scales:{...BS,y:{...BS.y,ticks:{...BS.y.ticks,callback:v=>v+' hrs'}}}}});

  // ── Temporal ──
  const DS=D.dow_labels.map(d=>d.substring(0,3));
  CH.dow=new Chart(ctx('c-dow'),{type:'bar',data:{labels:DS,datasets:[{label:'Sheets',data:new Array(7).fill(0),backgroundColor:DS.map(d=>d==='Fri'||d==='Sat'?'#ff6b6b55':'#4f7cffcc'),borderColor:DS.map(d=>d==='Fri'||d==='Sat'?'#ff6b6b':'#4f7cff'),borderWidth:1,borderRadius:4}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL},scales:{...BS}}});
  const HL=Array.from({length:24},(_,i)=>i===0?'12am':i<12?i+'am':i===12?'12pm':(i-12)+'pm');
  CH.hod=new Chart(ctx('c-hod'),{type:'bar',data:{labels:HL,datasets:[{label:'Sheets',data:new Array(24).fill(0),backgroundColor:new Array(24).fill('#4f7cff55'),borderWidth:0,borderRadius:2}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL},scales:{...BS}}});

  // ── Dev & Complexity ──
  CH.devtop=new Chart(ctx('c-devtop'),{type:'bar',data:{labels:[],datasets:[{label:'Unit Updates',data:[],backgroundColor:MC.map(c=>c+'cc'),borderColor:MC,borderWidth:1,borderRadius:3}]},options:{responsive:true,maintainAspectRatio:false,indexAxis:'y',plugins:{legend:NL,tooltip:{callbacks:{label:c=>{const d=CH._devData[c.dataIndex];return[' Updates: '+c.parsed.x.toLocaleString(),' Sheets: '+d.sheets];}}}},scales:{x:{grid:{color:'#2d3148'},ticks:{color:'#8b91a8',font:{size:10},callback:kFmt}},y:{grid:{display:false},ticks:{color:'#e8eaf0',font:{size:10}}}}}});
  CH._devData=[];
  CH.cplx=new Chart(ctx('c-cplx'),{type:'bar',data:{labels:D.complexity_labels,datasets:[{label:'Sheets',data:new Array(11).fill(0),backgroundColor:D.complexity_labels.map((_,i)=>`hsl(${220+i*7},65%,58%)cc`),borderWidth:0,borderRadius:3}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:NL,tooltip:{callbacks:{title:c=>c[0].label+' proj/phase(s)',label:c=>' '+c.parsed.y.toLocaleString()+' sheets'}}},scales:{...BS,x:{...BS.x,title:{display:true,text:'Projects/Phases per Sheet',color:'#8b91a8',font:{size:10}}}}}});
}

function upd(c){c.update('none');}
function setD(c,i,d){c.data.datasets[i].data=d;}

function refresh(){
  updateSummary();
  const mm=fMM(),mw=fMW(),dow=fDOW(),hod=fHOD(),dev=fDEV(),cplx=fCPLX(),uniq=fUNIQ();
  const maggs=memberAggs(mm,uniq);
  const totU=sumF(mm,'unit_updates');

  // ── KPIs ──
  const tSheets=sumF(mm,'sheets'),tUnits=totU,tAct=sumF(mm,'active_min'),tEnt=sumF(mm,'entry_min');
  const tProj=sumF(mm,'unique_projects'),tPhases=sumF(mm,'unique_phases'),tDevs=sumF(mm,'unique_devs');
  const selWks=SEL_M.size*4.3;

  document.getElementById('hdr-sheets').textContent=fmt(tSheets);
  document.getElementById('hdr-units').textContent=fmt(tUnits);
  document.getElementById('hdr-projects').textContent=fmt(tProj);
  document.getElementById('hdr-members').textContent=SEL_U.size;

  document.getElementById('k-sheets').textContent=fmt(tSheets);
  document.getElementById('k-spw').textContent=selWks>0?(tSheets/selWks).toFixed(0)+'/week':'--';
  document.getElementById('k-units').textContent=fmt(tUnits);
  document.getElementById('k-ups').textContent=tSheets>0?Math.round(tUnits/tSheets)+' upd/sheet':'--';
  document.getElementById('k-hrs').textContent=fmt(tAct/60,0);
  document.getElementById('k-hpw').textContent=selWks>0?(tAct/60/selWks).toFixed(1)+' hrs/wk':'--';
  document.getElementById('k-total-hrs').textContent=fmt(tEnt/60,0);
  document.getElementById('k-util').textContent=tEnt>0?(tAct/tEnt*100).toFixed(0)+'% utilization':'--';
  document.getElementById('k-proj').textContent=fmt(tProj);
  document.getElementById('k-ppw').textContent=selWks>0?(tProj/selWks).toFixed(0)+'/week':'--';
  document.getElementById('k-phases').textContent=fmt(tPhases);
  document.getElementById('k-phw').textContent=selWks>0?(tPhases/selWks).toFixed(0)+'/week':'--';
  document.getElementById('k-devs').textContent=fmt(tDevs);
  document.getElementById('k-dpw').textContent=selWks>0?(tDevs/selWks).toFixed(0)+'/week':'--';
  document.getElementById('k-mps').textContent=tSheets>0?(tAct/tSheets/60).toFixed(1):'--';
  document.getElementById('k-mps2').textContent=tSheets>0?(tEnt/tSheets/60).toFixed(1)+' hrs total':'--';

  // ═══ CAPACITY CHARTS ═══

  // Daily avg (horizontal, HOURS)
  const actM=maggs.filter(m=>m.active_days>0);
  CH.dailyAvg.data.labels=actM.map(m=>m.name);
  CH.dailyAvg.data.datasets[0].data=actM.map(m=>m.avg_act_hrs);
  CH.dailyAvg.data.datasets[1].data=actM.map(m=>m.avg_tot_hrs);
  CH.dailyAvg.data.datasets[0].backgroundColor=actM.map(m=>MC[D.members.indexOf(m.name)%MC.length]+'cc');
  CH.dailyAvg.data.datasets[0].borderColor=actM.map(m=>MC[D.members.indexOf(m.name)%MC.length]);
  upd(CH.dailyAvg);

  // Team WoW (HOURS)
  const wAct=new Array(NW).fill(0),wEnt=new Array(NW).fill(0),wDays=new Array(NW).fill(0);
  mw.forEach(r=>{if(r.week_idx>=0){wAct[r.week_idx]+=(r.active_min||0);wEnt[r.week_idx]+=(r.entry_min||0);wDays[r.week_idx]+=(r.active_days||0);}});
  setD(CH.wowTeam,0,wAct.map((v,i)=>wDays[i]>0?+(v/wDays[i]/60).toFixed(2):0));
  setD(CH.wowTeam,1,wEnt.map((v,i)=>wDays[i]>0?+(v/wDays[i]/60).toFixed(2):0));
  upd(CH.wowTeam);

  // WoW active per member (HOURS)
  const wMA={},wME={},wMD={};
  D.members.forEach(u=>{wMA[u]=new Array(NW).fill(0);wME[u]=new Array(NW).fill(0);wMD[u]=new Array(NW).fill(0);});
  mw.forEach(r=>{if(wMA[r.member]&&r.week_idx>=0){wMA[r.member][r.week_idx]+=(r.active_min||0);wME[r.member][r.week_idx]+=(r.entry_min||0);wMD[r.member][r.week_idx]+=(r.active_days||0);}});
  CH.wowAct.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wMA[u].map((v,j)=>wMD[u][j]>0?+(v/wMD[u][j]/60).toFixed(2):0);ds.hidden=!SEL_U.has(u);});upd(CH.wowAct);
  CH.wowTot.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wME[u].map((v,j)=>wMD[u][j]>0?+(v/wMD[u][j]/60).toFixed(2):0);ds.hidden=!SEL_U.has(u);});upd(CH.wowTot);

  // Capacity headroom bar
  CH.capacity.data.labels=actM.map(m=>m.name);
  CH.capacity.data.datasets[0].data=actM.map(m=>m.avg_tot_hrs);
  CH.capacity.data.datasets[1].data=actM.map(m=>Math.max(0,MAX_DAILY_HRS-m.avg_tot_hrs));
  CH.capacity.data.datasets[0].backgroundColor=actM.map(m=>MC[D.members.indexOf(m.name)%MC.length]+'88');
  CH.capacity.data.datasets[0].borderColor=actM.map(m=>MC[D.members.indexOf(m.name)%MC.length]);
  upd(CH.capacity);

  // Capacity cards
  renderCapCards(actM);

  // ═══ WEEKLY WORKLOAD ═══
  setD(CH.wkProj,0,byWeek(mw,'unique_projects'));
  setD(CH.wkProj,1,byWeek(mw,'unique_phases'));
  upd(CH.wkProj);

  setD(CH.wkUniq,0,byWeek(mw,'unique_units'));upd(CH.wkUniq);
  setD(CH.wkDevs,0,byWeek(mw,'unique_devs'));upd(CH.wkDevs);

  setD(CH.wkTeam,0,byWeek(mw,'sheets'));
  setD(CH.wkTeam,1,byWeek(mw,'active_min').map(v=>+(v/60).toFixed(1)));
  upd(CH.wkTeam);

  // ═══ MEMBER WEEKLY ═══
  const wmP=byWeekMember(mw,'unique_projects'),wmU=byWeekMember(mw,'unique_units'),wmDv=byWeekMember(mw,'unique_devs'),wmH=byWeekMember(mw,'active_min');
  CH.wkProjM.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wmP[u];ds.hidden=!SEL_U.has(u);});upd(CH.wkProjM);
  CH.wkUniqM.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wmU[u];ds.hidden=!SEL_U.has(u);});upd(CH.wkUniqM);
  CH.wkDevsM.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wmDv[u];ds.hidden=!SEL_U.has(u);});upd(CH.wkDevsM);
  CH.wkHrsM.data.datasets.forEach((ds,i)=>{const u=D.members[i];ds.data=wmH[u].map(v=>+(v/60).toFixed(1));ds.hidden=!SEL_U.has(u);});upd(CH.wkHrsM);

  // ═══ VOLUME ═══
  setD(CH.msheets,0,byMonth(mm,'sheets'));upd(CH.msheets);
  setD(CH.unique,0,byMonth(mm,'unit_updates'));
  const bU=new Array(NM).fill(0);uniq.forEach(r=>{if(r.month_idx>=0)bU[r.month_idx]+=(r.total||0);});
  setD(CH.unique,1,bU);upd(CH.unique);

  ['new','mod','miss','ret','unmod'].forEach((k,i)=>{setD(CH.status,i,byMonth(mm,k));});upd(CH.status);

  const tot_unmod=sumF(mm,'unmod'),tot_mod=sumF(mm,'mod'),tot_new=sumF(mm,'new'),tot_miss=sumF(mm,'miss'),tot_ret=sumF(mm,'ret');
  CH.donut.data.datasets[0].data=[tot_unmod,tot_mod,tot_new,tot_miss,tot_ret];
  CH.donut.options.plugins.tooltip={callbacks:{label:c=>' '+(totU>0?(c.parsed/totU*100).toFixed(1):0)+'%  ('+c.parsed.toLocaleString()+')'}};
  upd(CH.donut);

  const mms=byMM(mm,'sheets'),mmu=byMM(mm,'unit_updates'),actU=D.members.filter(u=>SEL_U.has(u));
  CH.mSheets.data.datasets.forEach((ds,i)=>{const idx=actU.indexOf(D.members[i]);ds.data=idx>=0?mms[idx]:new Array(NM).fill(0);ds.hidden=!SEL_U.has(D.members[i]);});upd(CH.mSheets);
  CH.mUnits.data.datasets.forEach((ds,i)=>{const idx=actU.indexOf(D.members[i]);ds.data=idx>=0?mmu[idx]:new Array(NM).fill(0);ds.hidden=!SEL_U.has(D.members[i]);});upd(CH.mUnits);

  // ═══ WORKFLOW ═══
  const st=stageTotals(mm);
  setD(CH.stTotal,0,D.stage_labels.map(l=>+(st[l]||0).toFixed(1)));upd(CH.stTotal);
  const top6=D.stage_labels.map(l=>({l,v:st[l]||0})).sort((a,b)=>b.v-a.v).slice(0,6).map(x=>x.l);
  top6.forEach((lbl,i)=>{CH.stTrend.data.datasets[i].label=lbl;CH.stTrend.data.datasets[i].data=stageByMonth(mm,lbl);});upd(CH.stTrend);

  // ═══ TEMPORAL ═══
  const dc=new Array(7).fill(0);dow.forEach(r=>{const idx=D.dow_labels.indexOf(r.dow);if(idx>=0)dc[idx]+=(r.sheets||0);});setD(CH.dow,0,dc);upd(CH.dow);
  const hc=new Array(24).fill(0);hod.forEach(r=>{if(r.hour>=0&&r.hour<24)hc[r.hour]+=(r.sheets||0);});
  CH.hod.data.datasets[0].data=hc;CH.hod.data.datasets[0].backgroundColor=hc.map(v=>v>1500?'#38d9a9cc':v>800?'#4f7cffcc':'#4f7cff44');upd(CH.hod);

  // ═══ DEV & COMPLEXITY ═══
  const dAgg={};dev.forEach(r=>{if(!dAgg[r.dev])dAgg[r.dev]={name:r.dev,sheets:0,units:0};dAgg[r.dev].sheets+=r.sheets;dAgg[r.dev].units+=r.unit_updates;});
  const dArr=Object.values(dAgg).sort((a,b)=>b.units-a.units).slice(0,30);
  CH._devData=dArr;
  CH.devtop.data.labels=dArr.map(d=>d.name.length>28?d.name.slice(0,28)+'...':d.name);
  CH.devtop.data.datasets[0].data=dArr.map(d=>d.units);upd(CH.devtop);

  const cc=new Array(11).fill(0);cplx.forEach(r=>{const idx=Math.min((r.cplx||1),11)-1;if(idx>=0)cc[idx]+=(r.sheets||0);});setD(CH.cplx,0,cc);upd(CH.cplx);

  // ═══ TABLES ═══
  renderMemberTable(maggs,totU);
  renderDevTable(dArr,totU);
}

// ── Capacity cards ──
function renderCapCards(actM){
  if(!actM.length){document.getElementById('cap-container').innerHTML='<p style="color:var(--muted)">No data</p>';return;}
  const bestSheets=Math.max(...actM.map(m=>m.avg_daily_sheets));
  const bestAct=Math.max(...actM.map(m=>m.avg_act_hrs));
  const html=actM.map(m=>{
    const col=MC[D.members.indexOf(m.name)%MC.length];
    const timeHead=m.headroom;
    const throughGap=m.avg_daily_sheets>0?Math.max(0,((bestSheets/m.avg_daily_sheets)-1)*100).toFixed(0):0;
    const prodGain=m.utilization>0?Math.max(0,((100/m.utilization)-1)*100).toFixed(0):0;
    const combined=Math.min(Math.round((+timeHead + +throughGap)/2),200);
    const fillW=Math.min(combined,200)/2;
    return `<div class="cap-card">
      <div class="cap-name" style="color:${col}">${m.name}</div>
      <div class="cap-pct">+${combined}%</div>
      <div class="cap-label">Combined Load Increase Potential</div>
      <div class="cap-bar"><div class="cap-fill" style="width:${fillW}%;background:${col}"></div></div>
      <div class="cap-detail">
        <strong>Time headroom:</strong> +${timeHead}% (${m.avg_tot_hrs.toFixed(1)} of 8 hrs used)<br>
        <strong>Throughput gap:</strong> +${throughGap}% vs best performer (${bestSheets.toFixed(1)} sheets/day)<br>
        <strong>Product efficiency:</strong> +${prodGain}% if idle time eliminated (${m.utilization}% util)
      </div>
    </div>`;
  }).join('');
  document.getElementById('cap-container').innerHTML=html;
}

// ── Member table ──
let mSC=9,mSD=-1;
function renderMemberTable(aggs,totU){
  const cols=['rank','name','sheets','units','unique_units','unique_projects','unique_phases','unique_devs','active_days','avg_act_hrs','avg_tot_hrs','utilization','avg_daily_sheets','headroom'];
  const data=[...aggs].sort((a,b)=>{const k=cols[mSC];const av=a[k]??0,bv=b[k]??0;return(typeof av==='number'?(av-bv):String(av).localeCompare(String(bv)))*mSD;});
  const cm={};D.members.forEach((u,i)=>{cm[u]=MC[i%MC.length];});
  document.getElementById('tb-members').innerHTML=data.map((m,i)=>{
    const col=cm[m.name]||'#8b91a8';
    const utilCls=m.utilization>50?'pg3':m.utilization>30?'py3':'pr3';
    const headCls=m.headroom>80?'pg3':m.headroom>40?'py3':'pr3';
    const uStr=m.unique_units>0?m.unique_units.toLocaleString():'<span style="color:var(--muted)">--</span>';
    return`<tr>
      <td class="rank">${i+1}</td>
      <td><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${col};margin-right:7px;vertical-align:middle;"></span><strong>${m.name}</strong></td>
      <td>${m.sheets.toLocaleString()}</td>
      <td>${m.units.toLocaleString()}</td>
      <td>${uStr}</td>
      <td>${m.unique_projects}</td>
      <td>${m.unique_phases}</td>
      <td>${m.unique_devs}</td>
      <td>${m.active_days}</td>
      <td><strong>${m.avg_act_hrs.toFixed(1)}</strong></td>
      <td>${m.avg_tot_hrs.toFixed(1)}</td>
      <td><span class="pill3 ${utilCls}">${m.utilization}%</span></td>
      <td>${m.avg_daily_sheets.toFixed(1)}</td>
      <td><span class="pill3 ${headCls}">+${m.headroom}%</span></td>
    </tr>`;
  }).join('');
}
window.sM=function(c){mSC===c?mSD*=-1:(mSC=c,mSD=-1);refresh();};

// ── Dev table ──
let dSC=3,dSD=-1;let _lDA=[],_lDT=0;
function renderDevTable(dArr,tot){
  _lDA=dArr;_lDT=tot;
  const cols=['rank','name','sheets','units','uniq','pct','ups'];
  const data=dArr.map(d=>({...d,uniq:D.dev_uniq[d.name]||0,pct:tot>0?d.units/tot*100:0,ups:d.sheets>0?Math.round(d.units/d.sheets):0}));
  data.sort((a,b)=>{const k=cols[dSC];return(typeof a[k]==='number'?(a[k]-b[k]):String(a[k]).localeCompare(String(b[k])))*dSD;});
  document.getElementById('tb-devs').innerHTML=data.map((d,i)=>{
    const uStr=d.uniq>0?d.uniq.toLocaleString():'<span style="color:var(--muted)">--</span>';
    return`<tr>
    <td class="rank">${i+1}</td>
    <td><strong>${d.name}</strong></td>
    <td>${d.sheets.toLocaleString()}</td>
    <td>${d.units.toLocaleString()}</td>
    <td>${uStr}</td>
    <td><span class="pill3 pb3">${d.pct.toFixed(1)}%</span></td>
    <td>${d.ups.toLocaleString()}</td>
  </tr>`;}).join('');
}
window.sD=function(c){dSC===c?dSD*=-1:(dSC=c,dSD=-1);renderDevTable(_lDA,_lDT);};

buildPills();initCharts();refresh();
</script>
</body>
</html>"""

with open('ingestion_team_dashboard.html','w',encoding='utf-8') as f:
    f.write(HTML)
print("Dashboard written:", len(HTML), "chars")
