import json
import os
import re
import math
import datetime
import statistics
from collections import Counter, defaultdict

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# --- NOVO TEMA CLARO ---
COLORS = ['#4E79A7','#F28E2B','#E15759','#76B7B2','#59A14F',
          '#EDC948','#B07AA1','#FF9DA7','#9C755F','#BAB0AC']
BG     = '#ffffff'
FG     = '#1a1a1a'
ACCENT = '#4E79A7'

def style_ax(ax, title='', xlabel='', ylabel=''):
    ax.set_facecolor('#ffffff')
    ax.tick_params(colors=FG, labelsize=9)
    ax.xaxis.label.set_color(FG)
    ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG)
    for spine in ax.spines.values():
        spine.set_color('#cccccc')
    if title:  ax.set_title(title, fontsize=12, pad=10, fontweight='bold')
    if xlabel: ax.set_xlabel(xlabel, fontsize=10)
    if ylabel: ax.set_ylabel(ylabel, fontsize=10)

plt.rcParams.update({
    'figure.facecolor': BG,
    'savefig.facecolor': BG,
    'text.color': FG,
    'axes.facecolor': BG,
    'axes.edgecolor': '#cccccc',
    'grid.color': '#e0e0e0',
    'grid.alpha': 0.7,
    'xtick.color': FG,
    'ytick.color': FG,
    'font.family': 'sans-serif',
})

OUT = 'relatorio_figuras'
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------
# MC1
# ---------------------------------------------------------
print("Gerando figuras MC1...")
with open(r'VAST_Challenge_2026_MC1\VAST_Challenge_2026_MC1\MC1_final_00.json', 'r', encoding='utf-8') as f:
    mc1 = json.load(f)

rounds = mc1['rounds']
all_comms = []
for r in rounds:
    for c in r.get('communications', []):
        c['_round_hour'] = r['hour']
        all_comms.append(c)

agent_ids    = [c.get('agent_id','') for c in all_comms]
agent_counts = Counter(agent_ids)
channels     = [c.get('channel','') for c in all_comms]
chan_counts   = Counter(channels)

# Fig 1 - Agentes e canais
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor(BG)

ax = axes[0]
agents_sorted = agent_counts.most_common()
labels_a = [a[0].replace('_agent','').replace('_',' ').title() for a,_ in agents_sorted]
vals_a   = [v for _,v in agents_sorted]
bars = ax.barh(labels_a, vals_a, color=COLORS[:len(vals_a)], edgecolor='none')
for bar, val in zip(bars, vals_a):
    ax.text(val + 5, bar.get_y() + bar.get_height()/2,
            str(val), va='center', ha='left', color=FG, fontsize=10)
style_ax(ax, 'Mensagens por Agente', 'Quantidade de Mensagens', 'Agente')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

ax = axes[1]
chan_sorted = chan_counts.most_common()
labels_c = [c[0].replace('_',' ').title() for c,_ in chan_sorted]
vals_c   = [v for _,v in chan_sorted]
wedges, texts_w, autotexts = ax.pie(
    vals_c, labels=None, autopct='%1.1f%%',
    colors=COLORS[:len(vals_c)], startangle=140,
    pctdistance=0.75, textprops={'color':'#000000','fontsize':9, 'fontweight':'bold'})
legend = ax.legend(wedges, labels_c, loc='lower center', ncol=2,
                   fontsize=9, framealpha=0.8,
                   bbox_to_anchor=(0.5, -0.15), facecolor=BG)
style_ax(ax, 'Distribuição por Canal de Comunicação')

plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig1_agentes_canais.png', dpi=150, bbox_inches='tight')
plt.close()

# Fig 5 - Heatmap (melhorado e maior)
agent_action_matrix = defaultdict(lambda: defaultdict(int))
for r in rounds:
    for p in r.get('participants', []):
        aid = p.get('agent_id', 'unknown')
        da  = p.get('declared_action') or 'None'
        agent_action_matrix[aid][da] += 1

all_da_types = sorted(set(
    da for agent_dict in agent_action_matrix.values() for da in agent_dict.keys()
))
all_agents_list = sorted(agent_action_matrix.keys())

# Limpar nomes de ações declaradas longos para melhor viz
cleaned_da_types = []
for da in all_da_types:
    if len(da) > 30:
        if ':' in da:
            cleaned_da_types.append(da.split(':')[0] + '...')
        else:
            cleaned_da_types.append(da[:30] + '...')
    else:
        cleaned_da_types.append(da)

matrix = np.zeros((len(all_agents_list), len(all_da_types)), dtype=int)
for i, ag in enumerate(all_agents_list):
    for j, da in enumerate(all_da_types):
        matrix[i, j] = agent_action_matrix[ag].get(da, 0)

# Aumentar tamanho da figura
fig, ax = plt.subplots(figsize=(14, 8))
fig.patch.set_facecolor(BG)
im = ax.imshow(matrix, cmap='Blues', aspect='auto')

ax.set_xticks(range(len(all_da_types)))
ax.set_xticklabels(cleaned_da_types, rotation=45, ha='right', fontsize=10)
ax.set_yticks(range(len(all_agents_list)))
ax.set_yticklabels([a.replace('_agent','').title() for a in all_agents_list], fontsize=11)

for i in range(len(all_agents_list)):
    for j in range(len(all_da_types)):
        if matrix[i,j] > 0:
            color = 'white' if matrix[i,j] > matrix.max() / 2 else 'black'
            ax.text(j, i, str(matrix[i,j]), ha='center', va='center', color=color, fontsize=10, fontweight='bold')

cbar = plt.colorbar(im, ax=ax, fraction=0.03)
style_ax(ax, 'Ações Declaradas por Agente em Todas as Rodadas')
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig5_heatmap_acoes.png', dpi=150, bbox_inches='tight')
plt.close()

# ---------------------------------------------------------
# MC2 - Org Chart
# ---------------------------------------------------------
print("Gerando figura Org Chart do MC2...")
with open(r'VAST_Challenge_2026_MC2\VAST_Challenge_2026_MC2\org_chart.json', 'r', encoding='utf-8') as f:
    org_chart = json.load(f)

nodes = org_chart.get('nodes', [])
edges = org_chart.get('edges', [])
node_map = {n['id']: n for n in nodes}

dept_people = defaultdict(list)
for e in edges:
    src = e.get('source','')
    tgt = e.get('target','')
    src_node = node_map.get(src, {})
    tgt_node = node_map.get(tgt, {})
    
    if tgt_node.get('type') == 'person':
        if src_node.get('type') == 'department':
            dept_people[src_node['label']].append(tgt_node['label'])
        elif src_node.get('type') == 'team':
            dept_people['Team: ' + src_node['label']].append(tgt_node['label'])

dept_counts = {k: len(v) for k, v in dept_people.items()}

fig, ax = plt.subplots(figsize=(14, 8))
fig.patch.set_facecolor(BG)

dept_sorted = sorted(dept_counts.items(), key=lambda x: x[1], reverse=True)
d_labels = [d for d,_ in dept_sorted]
d_vals   = [v for _,v in dept_sorted]

bars = ax.barh(d_labels, d_vals, color=COLORS[0], edgecolor='none', alpha=0.9)
for bar, val in zip(bars, d_vals):
    ax.text(val + 0.1, bar.get_y() + bar.get_height()/2,
            str(val), va='center', ha='left', color=FG, fontsize=10)

style_ax(ax, 'Distribuição dos Funcionários por Departamento/Equipe', 'Número de Funcionários', '')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

plt.tight_layout()
plt.savefig(f'{OUT}/mc2_fig4_orgchart.png', dpi=150, bbox_inches='tight')
plt.close()

print("Imagens atualizadas com tema claro!")
