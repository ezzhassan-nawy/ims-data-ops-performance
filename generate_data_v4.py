"""
v4 — capacity-focused data with UNIQUE counts for projects, phases, devs, units.
Uses sets throughout to count distinct values, not sums.
"""
import csv, json
from collections import defaultdict
from datetime import datetime, timedelta

def parse_date(s):
    if not s: return None
    s = s.strip()
    for fmt in ('%d/%m/%Y, %I:%M %p', '%m/%d/%Y, %I:%M %p'):
        try: return datetime.strptime(s, fmt)
        except: pass
    return None

def clean_num(s):
    if not s: return 0.0
    try: return float(str(s).replace(',',''))
    except: return 0.0

START = datetime(2025, 9, 1)
END   = datetime(2026, 6, 1)

MONTHS      = ['2025-09','2025-10','2025-11','2025-12','2026-01','2026-02','2026-03','2026-04','2026-05']
MONTH_LABELS= ['Sep 25','Oct 25','Nov 25','Dec 25','Jan 26','Feb 26','Mar 26','Apr 26','May 26']
MONTH_IDX   = {m: i for i,m in enumerate(MONTHS)}

MAIN_TEAM = ['Mariam Taha','yara.salah','sara.wael','aishaa.alaa','omnia.moheb','basant.ahmed','Menna Hisham']
DISPLAY   = {
    'Mariam Taha':'Mariam Taha','yara.salah':'Yara Salah','sara.wael':'Sara Wael',
    'aishaa.alaa':'Aishaa Alaa','omnia.moheb':'Omnia Moheb','basant.ahmed':'Basant Ahmed',
    'Menna Hisham':'Menna Hisham'
}

STAGES = [
    ('ocr_processing_active_minutes','OCR Processing'),
    ('initial_setup_active_minutes','Initial Setup'),
    ('sheet_preparation_active_minutes','Sheet Prep'),
    ('mapping_active_minutes','Mapping'),
    ('transformation_active_minutes','Transformation'),
    ('standardization_active_minutes','Standardization'),
    ('final_review_active_minutes','Final Review'),
    ('payment_plans_active_minutes','Payment Plans'),
    ('floor_plan_active_minutes','Floor Plan'),
    ('images_active_minutes','Images'),
    ('grouping_active_minutes','Grouping'),
]
STAGE_LABELS = [lbl for _,lbl in STAGES]

WEEKS = []
cur = datetime(2025, 8, 25)
while cur < END:
    WEEKS.append(cur.strftime('%G-W%V'))
    cur += timedelta(weeks=1)
WEEK_LABELS = []
cur = datetime(2025, 8, 25)
while cur < END:
    WEEK_LABELS.append(cur.strftime('%b %d'))
    cur += timedelta(weeks=1)
WEEK_IDX = {w: i for i, w in enumerate(WEEKS)}
WEEK_MONTH = {}
cur = datetime(2025, 8, 25)
for wk in WEEKS:
    m = cur.strftime('%Y-%m')
    WEEK_MONTH[wk] = MONTH_IDX.get(m, -1)
    cur += timedelta(weeks=1)

DOW_ORDER = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 1: Load dev file — build mappings & core per-(member,month/week) data
# ═══════════════════════════════════════════════════════════════════════════════
print("Loading dev file...", flush=True)
with open('finalized-sheets-dev.csv', encoding='utf-8') as f:
    all_rows = list(csv.DictReader(f))

filtered = []
att_to_month    = {}
att_to_week_idx = {}
att_to_uploader = {}
att_to_dev      = {}

for r in all_rows:
    d = parse_date(r.get('created_at',''))
    if d and START <= d < END:
        filtered.append((d, r))
        att = r['attachment_id'].replace(',','')
        att_to_month[att]    = d.strftime('%Y-%m')
        att_to_uploader[att] = r['uploader_name']
        att_to_dev[att]      = r['developer_name']
        wk = d.strftime('%G-W%V')
        att_to_week_idx[att] = WEEK_IDX.get(wk, -1)
print(f"  {len(filtered)} rows in range", flush=True)

# ── Per-(member, month) grain ─────────────────────────────────────────────────
mm_data = {}

for d, r in filtered:
    u = r['uploader_name']
    if u not in MAIN_TEAM: continue
    m   = d.strftime('%Y-%m')
    mi  = MONTH_IDX.get(m, -1)
    if mi < 0: continue
    name = DISPLAY[u]
    key  = (name, mi)
    if key not in mm_data:
        mm_data[key] = {
            'member': name, 'month_idx': mi,
            'sheets':0, 'unit_updates':0,
            'new':0,'mod':0,'unmod':0,'miss':0,'ret':0,
            'active_min':0.0,'entry_min':0.0,
            'res_sheets':0,'com_sheets':0,
            'stages':{lbl:0.0 for lbl in STAGE_LABELS},
            'active_days':set(),
            'unique_devs':set(),
            # projects/phases will be added from proj file
            '_unique_projects':set(),
            '_unique_phases':set(),
        }
    x = mm_data[key]
    x['sheets'] += 1
    x['unit_updates'] += int(clean_num(r.get('total_units',0)))
    x['new']    += int(clean_num(r.get('new_units',0)))
    x['mod']    += int(clean_num(r.get('modified_units',0)))
    x['unmod']  += int(clean_num(r.get('unmodified_units',0)))
    x['miss']   += int(clean_num(r.get('missing_units',0)))
    x['ret']    += int(clean_num(r.get('returned_units',0)))
    x['active_min'] += clean_num(r.get('total_active_time_minutes',0))
    x['entry_min']  += clean_num(r.get('total_entry_time_minutes',0))
    if r.get('is_residential') == '1': x['res_sheets'] += 1
    if r.get('is_commercial')  == '1': x['com_sheets']  += 1
    for col, lbl in STAGES:
        x['stages'][lbl] += clean_num(r.get(col,0))
    x['active_days'].add(d.strftime('%Y-%m-%d'))
    x['unique_devs'].add(r['developer_name'])

# ── Per-(member, week) grain ─────────────────────────────────────────────────
mw_data = {}
for d, r in filtered:
    u = r['uploader_name']
    if u not in MAIN_TEAM: continue
    name = DISPLAY[u]
    wk   = d.strftime('%G-W%V')
    wi   = WEEK_IDX.get(wk, -1)
    if wi < 0: continue
    key  = (name, wi)
    if key not in mw_data:
        mw_data[key] = {
            'member':name,'week_idx':wi,'month_idx':WEEK_MONTH.get(wk,-1),
            'sheets':0,'unit_updates':0,'active_min':0.0,'entry_min':0.0,
            'unique_devs':set(),'active_days':set(),
            '_unique_projects':set(),'_unique_phases':set(),
            '_unique_units':set(),
        }
    x = mw_data[key]
    x['sheets']       += 1
    x['unit_updates'] += int(clean_num(r.get('total_units',0)))
    x['active_min']   += clean_num(r.get('total_active_time_minutes',0))
    x['entry_min']    += clean_num(r.get('total_entry_time_minutes',0))
    x['unique_devs'].add(r['developer_name'])
    x['active_days'].add(d.strftime('%Y-%m-%d'))

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 2: Load proj file — unique projects and phases per (member, month/week)
# ═══════════════════════════════════════════════════════════════════════════════
print("Loading proj file for unique projects/phases...", flush=True)
with open('finalized-sheets-proj.csv', encoding='utf-8') as f:
    proj_rows = list(csv.DictReader(f))

proj_count = 0
for r in proj_rows:
    d = parse_date(r.get('created_at',''))
    if not d or d < START or d >= END: continue
    u = r.get('uploader_name','')
    if u not in MAIN_TEAM: continue
    name = DISPLAY[u]
    mi   = MONTH_IDX.get(d.strftime('%Y-%m'), -1)
    wk   = d.strftime('%G-W%V')
    wi   = WEEK_IDX.get(wk, -1)

    proj_name  = r.get('main_project_name_en','').strip()
    phase_name = r.get('phase_name_en','').strip()
    is_phase   = r.get('is_phase','0').strip()

    # Add unique project to monthly grain
    mm_key = (name, mi)
    if mm_key in mm_data and proj_name:
        mm_data[mm_key]['_unique_projects'].add(proj_name)
        if is_phase == '1' and phase_name:
            mm_data[mm_key]['_unique_phases'].add((proj_name, phase_name))

    # Add unique project to weekly grain
    mw_key = (name, wi)
    if mw_key in mw_data and proj_name:
        mw_data[mw_key]['_unique_projects'].add(proj_name)
        if is_phase == '1' and phase_name:
            mw_data[mw_key]['_unique_phases'].add((proj_name, phase_name))

    proj_count += 1

print(f"  {proj_count} proj rows processed", flush=True)

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 3: Load properties file — unique units per (member, month/week) and per dev
# ═══════════════════════════════════════════════════════════════════════════════
print("Processing properties file for unique units...", flush=True)

# Per (member, month): unique units by status
uniq_mm = {}
# Per (developer): unique units
dev_unique_units = defaultdict(set)

prop_count = 0
with open('finalized-sheets-properties.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        att = row['attachment_id']
        m   = att_to_month.get(att)
        u   = att_to_uploader.get(att,'')
        if not m or u not in MAIN_TEAM: continue
        mi   = MONTH_IDX.get(m, -1)
        if mi < 0: continue
        name = DISPLAY[u]
        pid  = row['detailed_property_id']
        status = row['status']
        dev_name = att_to_dev.get(att,'')

        # Per (member, month) unique units by status
        mm_key = (name, mi)
        if mm_key not in uniq_mm:
            uniq_mm[mm_key] = {'member':name,'month_idx':mi,
                               'new':set(),'mod':set(),'unmod':set(),'miss':set(),'ret':set()}
        if   status == 'new':        uniq_mm[mm_key]['new'].add(pid)
        elif status == 'modified':   uniq_mm[mm_key]['mod'].add(pid)
        elif status == 'unmodified': uniq_mm[mm_key]['unmod'].add(pid)
        elif status == 'missing':    uniq_mm[mm_key]['miss'].add(pid)
        elif status == 'returned':   uniq_mm[mm_key]['ret'].add(pid)

        # Per (member, week) unique units
        wi = att_to_week_idx.get(att, -1)
        mw_key = (name, wi)
        if mw_key in mw_data:
            mw_data[mw_key]['_unique_units'].add(pid)

        # Per developer unique units
        if dev_name:
            dev_unique_units[dev_name].add(pid)

        prop_count += 1

print(f"  {prop_count:,} property rows processed", flush=True)

# Serialize uniq_rows
uniq_rows = []
for key, x in uniq_mm.items():
    uniq_rows.append({
        'member':x['member'],'month_idx':x['month_idx'],
        'new':len(x['new']),'mod':len(x['mod']),'unmod':len(x['unmod']),
        'miss':len(x['miss']),'ret':len(x['ret']),
        'total':len(x['new']|x['mod']|x['unmod']|x['miss']|x['ret'])
    })

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 4: Serialize mm_rows and mw_rows (convert sets to counts)
# ═══════════════════════════════════════════════════════════════════════════════
mm_rows = []
for key, x in sorted(mm_data.items()):
    row = dict(x)
    row['active_days']      = len(x['active_days'])
    row['unique_devs']      = len(x['unique_devs'])
    row['unique_projects']  = len(x['_unique_projects'])
    row['unique_phases']    = len(x['_unique_phases'])
    del row['_unique_projects']
    del row['_unique_phases']
    mm_rows.append(row)

mw_rows = []
for _, v in sorted(mw_data.items()):
    row = dict(v)
    row['unique_devs']     = len(v['unique_devs'])
    row['active_days']     = len(v['active_days'])
    row['unique_projects'] = len(v['_unique_projects'])
    row['unique_phases']   = len(v['_unique_phases'])
    row['unique_units']    = len(v['_unique_units'])
    del row['_unique_projects']
    del row['_unique_phases']
    del row['_unique_units']
    mw_rows.append(row)

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 5: Other grains (DOW, HOD, dev_mm, complexity)
# ═══════════════════════════════════════════════════════════════════════════════
mdow_data = {}
mhod_data = {}
for d, r in filtered:
    u = r['uploader_name']
    if u not in MAIN_TEAM: continue
    name = DISPLAY[u]
    mi   = MONTH_IDX.get(d.strftime('%Y-%m'), -1)
    dow  = d.strftime('%A')
    hr   = d.hour
    key1 = (name, dow, mi)
    if key1 not in mdow_data:
        mdow_data[key1] = {'member':name,'dow':dow,'month_idx':mi,'sheets':0,'unit_updates':0}
    mdow_data[key1]['sheets'] += 1
    mdow_data[key1]['unit_updates'] += int(clean_num(r.get('total_units',0)))
    key2 = (name, hr, mi)
    if key2 not in mhod_data:
        mhod_data[key2] = {'member':name,'hour':hr,'month_idx':mi,'sheets':0}
    mhod_data[key2]['sheets'] += 1
mdow_rows = list(mdow_data.values())
mhod_rows = list(mhod_data.values())

# Dev-member-month with unique units
dev_mm_data = {}
for d, r in filtered:
    u = r['uploader_name']
    if u not in MAIN_TEAM: continue
    name = DISPLAY[u]
    mi   = MONTH_IDX.get(d.strftime('%Y-%m'), -1)
    if mi < 0: continue
    dev = r['developer_name']
    key = (dev, name, mi)
    if key not in dev_mm_data:
        dev_mm_data[key] = {'dev':dev,'member':name,'month_idx':mi,'sheets':0,'unit_updates':0}
    dev_mm_data[key]['sheets'] += 1
    dev_mm_data[key]['unit_updates'] += int(clean_num(r.get('total_units',0)))
dev_mm_rows = list(dev_mm_data.values())

# Dev unique units lookup (serialized)
dev_uniq_lookup = {dev: len(pids) for dev, pids in dev_unique_units.items()}

# Complexity
cplx_data = {}
for d, r in filtered:
    u = r['uploader_name']
    if u not in MAIN_TEAM: continue
    name = DISPLAY[u]
    mi   = MONTH_IDX.get(d.strftime('%Y-%m'), -1)
    if mi < 0: continue
    pp   = min(int(clean_num(r.get('projects_phases_in_entry',0))), 11)
    key  = (pp, name, mi)
    if key not in cplx_data:
        cplx_data[key] = {'cplx':pp,'member':name,'month_idx':mi,'sheets':0}
    cplx_data[key]['sheets'] += 1
cplx_rows = list(cplx_data.values())

# ═══════════════════════════════════════════════════════════════════════════════
# OUTPUT
# ═══════════════════════════════════════════════════════════════════════════════
out = {
    'months': MONTH_LABELS,
    'members': [DISPLAY[u] for u in MAIN_TEAM],
    'stage_labels': STAGE_LABELS,
    'week_labels': WEEK_LABELS,
    'dow_labels': DOW_ORDER,
    'complexity_labels': [str(i) if i<11 else '11+' for i in range(1,12)],
    'props_start_idx': MONTHS.index('2026-03'),

    'mm_rows':      mm_rows,
    'mw_rows':      mw_rows,
    'mdow_rows':    mdow_rows,
    'mhod_rows':    mhod_rows,
    'dev_mm_rows':  dev_mm_rows,
    'dev_uniq':     dev_uniq_lookup,
    'cplx_rows':    cplx_rows,
    'uniq_rows':    uniq_rows,
}

with open('embedded_data_v4.txt','w') as f:
    json.dump(out, f, separators=(',',':'))

sz = len(json.dumps(out))
print(f"Done -- {sz:,} chars", flush=True)
print(f"  mm_rows={len(mm_rows)} (unique_projects, unique_phases, unique_devs per member-month)", flush=True)
print(f"  mw_rows={len(mw_rows)} (unique_projects, unique_phases, unique_devs, unique_units per member-week)", flush=True)
print(f"  dev_mm={len(dev_mm_rows)}, dev_uniq_lookup={len(dev_uniq_lookup)} devs with unique unit counts", flush=True)
print(f"  uniq_rows={len(uniq_rows)} (unique units by status per member-month, Mar-Jun only)", flush=True)
