"""
MC2 - Analise Exploratoria Completa
VAST Challenge 2026 - Mini-Challenge 2
"""

import json
import os
import re
import math
from collections import Counter, defaultdict
import datetime
import statistics

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Palette
COLORS = ['#4E79A7','#F28E2B','#E15759','#76B7B2','#59A14F',
          '#EDC948','#B07AA1','#FF9DA7','#9C755F','#BAB0AC']
BG     = '#1a1a2e'
FG     = '#e0e0e0'
ACCENT = '#4E79A7'

def style_ax(ax, title='', xlabel='', ylabel=''):
    ax.set_facecolor('#16213e')
    ax.tick_params(colors=FG, labelsize=8)
    ax.xaxis.label.set_color(FG)
    ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG)
    for spine in ax.spines.values():
        spine.set_color('#333355')
    if title:  ax.set_title(title, fontsize=10, pad=6)
    if xlabel: ax.set_xlabel(xlabel, fontsize=8)
    if ylabel: ax.set_ylabel(ylabel, fontsize=8)

plt.rcParams.update({
    'figure.facecolor': BG,
    'savefig.facecolor': BG,
    'text.color': FG,
    'axes.facecolor': '#16213e',
    'axes.edgecolor': '#333355',
    'grid.color': '#2a2a4a',
    'grid.alpha': 0.5,
    'xtick.color': FG,
    'ytick.color': FG,
    'font.family': 'DejaVu Sans',
})

OUT = 'relatorio_figuras'
os.makedirs(OUT, exist_ok=True)

print("Carregando MC2 (pode demorar)...")
with open(r'VAST_Challenge_2026_MC2\VAST_Challenge_2026_MC2\MC2 data.json', 'r', encoding='utf-8') as f:
    mc2 = json.load(f)

print("Carregando org_chart...")
with open(r'VAST_Challenge_2026_MC2\VAST_Challenge_2026_MC2\org_chart.json', 'r', encoding='utf-8') as f:
    org_chart = json.load(f)

events = mc2['events']
print(f"  Total de eventos: {len(events)}")

# ---- Basic structure analysis -----------------------------------------------
print("Analisando estrutura...")

event_fields = Counter()
for e in events:
    for k in e.keys():
        event_fields[k] += 1

# short_name frequencies
short_names = [e.get('short_name', '') for e in events]
sn_counts   = Counter(short_names)

# parties analysis
all_parties = []
for e in events:
    all_parties.extend(e.get('parties', []))
party_counts = Counter(all_parties)

# Normalize party types
party_type_raw = [p.split(':')[0] for p in all_parties]
# Clean: keep only 'person', 'system', 'world', 'Agent/person', 'agent'
def norm_party_type(pt):
    pt_lower = pt.lower()
    if 'agent' in pt_lower and 'person' in pt_lower:
        return 'Agent/person'
    elif pt_lower == 'person':
        return 'person'
    elif pt_lower == 'system':
        return 'system'
    elif pt_lower == 'world':
        return 'world'
    elif pt_lower == 'agent':
        return 'agent'
    else:
        return 'person'  # full name = person

party_types_norm = Counter(norm_party_type(p.split(':')[0]) for p in all_parties)

# ---- Timestamp analysis -----------------------------------------------
print("Analisando timestamps...")
whens = [e['when'] for e in events if e.get('when') is not None]
ts_min = min(whens)
ts_max = max(whens)
dt_min = datetime.datetime.fromtimestamp(ts_min)
dt_max = datetime.datetime.fromtimestamp(ts_max)

# Convert all to datetime
def ts_to_dt(ts):
    try:
        return datetime.datetime.fromtimestamp(float(ts))
    except:
        return None

event_dts = [ts_to_dt(e['when']) for e in events if e.get('when')]

# Group by day
day_counts = Counter(dt.date() for dt in event_dts if dt)

# Group by hour for the key event period (May 2046)
may_events = [dt for dt in event_dts if dt and dt.year == 2046 and dt.month == 5]
hour_counts_may = Counter(dt.hour for dt in may_events)

# Group by short_name and day
sn_day = defaultdict(lambda: defaultdict(int))
for e in events:
    dt = ts_to_dt(e.get('when', 0))
    if dt:
        sn_day[e.get('short_name','')][dt.date()] += 1

# ---- Missing values -----------------------------------------------
print("Verificando qualidade...")
null_when   = sum(1 for e in events if e.get('when') is None)
null_sn     = sum(1 for e in events if not e.get('short_name'))
null_parties= sum(1 for e in events if not e.get('parties'))
null_details= sum(1 for e in events if not e.get('details'))
null_id     = sum(1 for e in events if e.get('id') is None)

# Duplicate ids
all_ids = [e.get('id') for e in events]
dup_ids = len(all_ids) - len(set(all_ids))

# Details text content analysis
print("Analisando texto em details...")
text_fields = ['task','details','subject','content','message','description','action','target']
all_text_snippets = []
for e in events:
    d = e.get('details', {})
    if isinstance(d, dict):
        for k in text_fields:
            v = d.get(k)
            if v and isinstance(v, str) and len(v) > 5:
                all_text_snippets.append(v)

print(f"  Text snippets from details: {len(all_text_snippets)}")
text_word_counts = [len(t.split()) for t in all_text_snippets]
all_detail_words = []
for t in all_text_snippets:
    all_detail_words.extend(re.findall(r'\b[a-zA-Z]{2,}\b', t.lower()))

stopwords = {'the','a','an','and','or','but','in','on','at','to','for','of',
             'with','is','are','was','were','be','been','has','have','had',
             'that','this','it','not','we','our','they','their','as','by',
             'from','i','you','he','she','if','will','can','my','your',
             'all','would','about','which','what','when','who','more',
             'his','her','its','do','did','does','so','no','up','out','into',
             'over','than','then','there','these','those','me','him','us','them',
             'person','agent','none','null','task','true','false'}

filtered_detail_words = [w for w in all_detail_words if w not in stopwords]
detail_word_freq = Counter(all_detail_words)
detail_word_freq_ns = Counter(filtered_detail_words)

# ---- org_chart analysis -----------------------------------------------
print("Analisando org_chart...")
org_nodes = org_chart.get('nodes', [])
org_links = org_chart.get('links', [])
dept_counts = Counter(n.get('department','') for n in org_nodes if n.get('department'))
role_counts = Counter(n.get('role','') for n in org_nodes if n.get('role'))

print(f"  Org nodes: {len(org_nodes)}, Links: {len(org_links)}")
print(f"  Departments: {dict(dept_counts)}")

# ---- STAT SUMMARY -----------------------------------------------
stats_mc2 = {
    'total_events': len(events),
    'unique_short_names': len(sn_counts),
    'unique_parties': len(party_counts),
    'null_when': null_when,
    'null_short_name': null_sn,
    'null_parties': null_parties,
    'null_details': null_details,
    'null_id': null_id,
    'duplicate_ids': dup_ids,
    'period_start': str(dt_min),
    'period_end': str(dt_max),
    'duration_days': (dt_max - dt_min).days,
    'total_text_snippets': len(all_text_snippets),
    'total_detail_words': len(all_detail_words),
    'unique_detail_words': len(detail_word_freq),
    'avg_words_detail': round(statistics.mean(text_word_counts) if text_word_counts else 0, 2),
    'org_nodes': len(org_nodes),
    'org_links': len(org_links),
}

print("\n=== MC2 Stats ===")
for k, v in stats_mc2.items():
    print(f"  {k}: {v}")

# ---- FIGURE 1 - Event type distribution -----------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(15, 6))
fig.patch.set_facecolor(BG)

ax = axes[0]
sn_sorted = sn_counts.most_common()
labels_sn = [s[0].replace('_',' ').title() for s,_ in sn_sorted]
vals_sn   = [v for _,v in sn_sorted]
y_pos = range(len(labels_sn))
bars  = ax.barh(labels_sn, vals_sn, color=COLORS[:len(vals_sn)], edgecolor='none')
for bar, val in zip(bars, vals_sn):
    ax.text(val + 100, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', ha='left', color=FG, fontsize=7)
style_ax(ax, 'Frequencia dos Tipos de Evento', 'Quantidade', 'Tipo de Evento')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

ax = axes[1]
top8_sn = sn_sorted[:8]
labels_p = [s.replace('_',' ').title() for s,_ in top8_sn]
vals_p   = [v for _,v in top8_sn]
wedges, texts_w, autotexts = ax.pie(
    vals_p, labels=None, autopct='%1.1f%%',
    colors=COLORS[:len(vals_p)], startangle=140,
    pctdistance=0.8, textprops={'color':FG,'fontsize':7})
for at in autotexts:
    at.set_fontsize(7)
legend = ax.legend(wedges, labels_p, loc='lower center', ncol=2,
                   fontsize=7, framealpha=0.3,
                   bbox_to_anchor=(0.5, -0.15), facecolor='#16213e')
for t in legend.get_texts():
    t.set_color(FG)
style_ax(ax, 'Top 8 Tipos de Evento (Proporcao)')

plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig1_tipos_evento.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 1 salva.")

# ---- FIGURE 2 - Timeline (events per day) -----------------------------------------------
fig, axes = plt.subplots(2, 1, figsize=(16, 9))
fig.patch.set_facecolor(BG)

ax = axes[0]
sorted_days = sorted(day_counts.keys())
day_vals    = [day_counts[d] for d in sorted_days]
day_labels  = [str(d) for d in sorted_days]
ax.fill_between(range(len(sorted_days)), day_vals, alpha=0.3, color=ACCENT)
ax.plot(range(len(sorted_days)), day_vals, 'o-', color=ACCENT, lw=1.5, ms=4)
ax.set_xticks(range(len(sorted_days)))
ax.set_xticklabels(day_labels, fontsize=7, rotation=45, ha='right')
style_ax(ax, 'Volume de Eventos por Dia', 'Data', 'Numero de Eventos')
ax.grid(axis='y', alpha=0.4)

# Highlight May 17 (key event date)
key_date = datetime.date(2046, 5, 17)
if key_date in sorted_days:
    ki = sorted_days.index(key_date)
    ax.axvline(ki, color='#FF6B6B', lw=2, linestyle='--')
    ax.text(ki+0.2, max(day_vals)*0.85, 'Evento\nChave\n17/05', color='#FF6B6B', fontsize=8)

ax = axes[1]
hours_sorted = sorted(hour_counts_may.keys())
hour_vals    = [hour_counts_may[h] for h in hours_sorted]
ax.bar(hours_sorted, hour_vals, color=COLORS[2], edgecolor='none', alpha=0.85)
style_ax(ax, 'Distribuicao de Eventos por Hora do Dia (Maio 2046)', 'Hora', 'Numero de Eventos')
ax.grid(axis='y', alpha=0.4)
ax.set_xticks(range(0, 24))

plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig2_timeline.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 2 salva.")

# ---- FIGURE 3 - Party analysis -----------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(15, 6))
fig.patch.set_facecolor(BG)

ax = axes[0]
# Top 20 parties
top_parties = [(p, c) for p, c in party_counts.most_common(20)]
p_labels = [p.split(':')[-1].replace('_', ' ').title() for p,_ in top_parties]
p_vals   = [v for _,v in top_parties]
bars = ax.barh(p_labels, p_vals, color=COLORS[:len(p_labels)], edgecolor='none')
for bar, val in zip(bars, p_vals):
    ax.text(val + 50, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', ha='left', color=FG, fontsize=7)
style_ax(ax, 'Top 20 Participantes Mais Ativos', 'Aparicoes', 'Participante')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

ax = axes[1]
pt_items = list(party_types_norm.most_common())
pt_labels = [p for p,_ in pt_items]
pt_vals   = [v for _,v in pt_items]
wedges, texts_w, autotexts = ax.pie(
    pt_vals, labels=None, autopct='%1.1f%%',
    colors=COLORS[:len(pt_vals)], startangle=140,
    pctdistance=0.8, textprops={'color':FG,'fontsize':8})
for at in autotexts:
    at.set_fontsize(8)
legend = ax.legend(wedges, pt_labels, loc='lower center', ncol=2,
                   fontsize=8, framealpha=0.3,
                   bbox_to_anchor=(0.5, -0.1), facecolor='#16213e')
for t in legend.get_texts():
    t.set_color(FG)
style_ax(ax, 'Tipos de Participante')

plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig3_participantes.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 3 salva.")

# ---- FIGURE 4 - Org chart departments -----------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor(BG)

ax = axes[0]
dept_sorted = dept_counts.most_common()
d_labels = [d.replace('_',' ').title() for d,_ in dept_sorted]
d_vals   = [v for _,v in dept_sorted]
bars = ax.bar(d_labels, d_vals, color=COLORS[:len(d_labels)], edgecolor='none', alpha=0.85)
for bar, val in zip(bars, d_vals):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.1,
            str(val), ha='center', va='bottom', color=FG, fontsize=8)
style_ax(ax, 'Funcionarios por Departamento (Org Chart)', 'Departamento', 'Numero de Pessoas')
ax.tick_params(axis='x', rotation=35)
ax.grid(axis='y', alpha=0.4)

ax = axes[1]
role_sorted = role_counts.most_common(10)
r_labels = [r.replace('_',' ').title() for r,_ in role_sorted]
r_vals   = [v for _,v in role_sorted]
bars = ax.barh(r_labels, r_vals, color=COLORS[1:len(r_labels)+1], edgecolor='none')
for bar, val in zip(bars, r_vals):
    ax.text(val + 0.1, bar.get_y() + bar.get_height()/2,
            str(val), va='center', ha='left', color=FG, fontsize=8)
style_ax(ax, 'Distribuicao de Cargos (Org Chart)', 'Quantidade', 'Cargo')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig4_orgchart.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 4 salva.")

# ---- FIGURE 5 - Top words in details -----------------------------------------------
fig, ax = plt.subplots(figsize=(14, 6))
fig.patch.set_facecolor(BG)
top_detail_words = detail_word_freq_ns.most_common(20)
wlabels = [w for w,_ in top_detail_words]
wcounts = [c for _,c in top_detail_words]
bars = ax.bar(wlabels, wcounts, color=COLORS[:len(wlabels)], edgecolor='none', alpha=0.85)
for bar, val in zip(bars, wcounts):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1,
            str(val), ha='center', va='bottom', color=FG, fontsize=7)
style_ax(ax, 'Top 20 Palavras em Campos de Detalhes (sem stopwords)', 'Palavra', 'Frequencia')
ax.tick_params(axis='x', rotation=40)
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig5_top_palavras_details.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 5 salva.")

# ---- FIGURE 6 - Event type evolution over days -----------------------------------------------
print("Criando fig 6 (evolucao temporal por tipo)...")
top_sn_list = [s for s,_ in sn_counts.most_common(6)]
sn_day_matrix = {}
for sn in top_sn_list:
    sn_day_matrix[sn] = [sn_day[sn].get(d, 0) for d in sorted_days]

fig, ax = plt.subplots(figsize=(16, 6))
fig.patch.set_facecolor(BG)
for i, sn in enumerate(top_sn_list):
    vals_norm = np.array(sn_day_matrix[sn], dtype=float)
    max_v = vals_norm.max()
    if max_v > 0:
        vals_norm = vals_norm / max_v
    label = sn.replace('_', ' ').title()
    ax.plot(range(len(sorted_days)), vals_norm, lw=2,
            color=COLORS[i % len(COLORS)], label=label)
ax.set_xticks(range(len(sorted_days)))
ax.set_xticklabels([str(d) for d in sorted_days], fontsize=6, rotation=45, ha='right')
ax.legend(fontsize=8, framealpha=0.3, facecolor='#16213e', loc='upper right')
style_ax(ax, 'Evolucao Temporal dos Tipos de Evento (normalizado por tipo)', 'Data', 'Freq. Relativa')
ax.grid(axis='y', alpha=0.3)
if key_date in sorted_days:
    ki = sorted_days.index(key_date)
    ax.axvline(ki, color='#FF6B6B', lw=2, linestyle='--')
    ax.text(ki+0.2, 0.9, '17/05\nEvento chave', color='#FF6B6B', fontsize=8)
plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig6_evolucao_tipos.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 6 salva.")

# ---- FIGURE 7 - Heatmap of agent activity per hour -----------------------------------------------
print("Criando fig 7 (heatmap atividade por hora)...")
# Only persons/agents (not system)
agent_names = sorted(set(
    p.split(':')[-1] for p in party_counts.keys()
    if p.startswith('Agent/person:') or p.startswith('person:')
    and party_counts[p] > 200
))[:20]

hour_agent_matrix = defaultdict(lambda: defaultdict(int))
for e in events:
    dt = ts_to_dt(e.get('when', 0))
    if dt and dt.year == 2046 and dt.month == 5:
        for p in e.get('parties', []):
            pname = p.split(':')[-1]
            if pname in agent_names or p.split(':')[-1].replace('_',' ').title() in agent_names:
                hour_agent_matrix[dt.hour][pname] += 1

hours_range = list(range(24))
matrix2 = np.zeros((len(agent_names), 24), dtype=int)
for h in hours_range:
    for i, an in enumerate(agent_names):
        matrix2[i, h] = hour_agent_matrix[h].get(an, 0)

fig, ax = plt.subplots(figsize=(16, 7))
fig.patch.set_facecolor(BG)
im = ax.imshow(matrix2, cmap='plasma', aspect='auto')
ax.set_xticks(range(24))
ax.set_xticklabels([f'{h:02d}h' for h in range(24)], fontsize=8)
ax.set_yticks(range(len(agent_names)))
ax.set_yticklabels([an.replace('_',' ').title() for an in agent_names], fontsize=7)
cbar = plt.colorbar(im, ax=ax, fraction=0.02)
cbar.ax.yaxis.set_tick_params(color=FG)
plt.setp(cbar.ax.yaxis.get_ticklabels(), color=FG)
style_ax(ax, 'Heatmap de Atividade por Hora do Dia (Maio 2046) - por Pessoa/Agente')
plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig7_heatmap_atividade.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 7 salva.")

# ---- FIGURE 8 - Missing values bar -----------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor(BG)
missing_data = {
    'when': null_when,
    'short_name': null_sn,
    'parties': null_parties,
    'details': null_details,
    'id': null_id,
}
missing_pct = {k: round(v/len(events)*100, 2) for k, v in missing_data.items()}
bars = ax.bar(list(missing_data.keys()),
              list(missing_pct.values()),
              color=COLORS[2], edgecolor='none', alpha=0.85)
for bar, val in zip(bars, missing_pct.values()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.005,
            f'{val}%', ha='center', va='bottom', color=FG, fontsize=9)
style_ax(ax, 'Percentual de Valores Faltantes por Campo (MC2)', 'Campo', '% Faltantes')
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig8_missing.png', dpi=150, bbox_inches='tight')
plt.close()
print("  MC2 Fig 8 salva.")

# ---- Save stats JSON -----------------------------------------------
with open(f'{OUT}/mc2_stats.json', 'w', encoding='utf-8') as f:
    json.dump({
        'stats': stats_mc2,
        'sn_counts': dict(sn_counts),
        'party_type_counts': dict(party_types_norm),
        'top_parties': [(p, int(c)) for p,c in party_counts.most_common(20)],
        'dept_counts': dict(dept_counts),
        'role_counts': dict(role_counts),
        'missing': {k: {'count': v, 'pct': round(v/len(events)*100,2)} for k,v in missing_data.items()},
        'top_detail_words': [(w, int(c)) for w,c in detail_word_freq_ns.most_common(30)],
        'duplicate_ids': dup_ids,
    }, f, indent=2, ensure_ascii=False)

print("\nMC2 analise concluida!")
print(f"Figuras salvas em '{OUT}/'")
