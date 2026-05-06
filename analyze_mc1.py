"""
MC1 - Análise Exploratória Completa
VAST Challenge 2026 - Mini-Challenge 1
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
import matplotlib.gridspec as gridspec
import numpy as np

# ── Palette (fundo branco, texto preto) ──────────────────────────────────────
COLORS = ['#4E79A7','#F28E2B','#E15759','#76B7B2','#59A14F',
          '#EDC948','#B07AA1','#FF9DA7','#9C755F','#BAB0AC']
BG     = 'white'
FG     = 'black'
ACCENT = '#4E79A7'

def style_ax(ax, title='', xlabel='', ylabel=''):
    ax.set_facecolor('white')
    ax.tick_params(colors='black', labelsize=9)
    ax.xaxis.label.set_color('black')
    ax.yaxis.label.set_color('black')
    ax.title.set_color('black')
    for spine in ax.spines.values():
        spine.set_color('#cccccc')
    if title:  ax.set_title(title, fontsize=11, pad=8, color='black')
    if xlabel: ax.set_xlabel(xlabel, fontsize=9, color='black')
    if ylabel: ax.set_ylabel(ylabel, fontsize=9, color='black')

plt.rcParams.update({
    'figure.facecolor': 'white',
    'savefig.facecolor': 'white',
    'text.color': 'black',
    'axes.facecolor': 'white',
    'axes.edgecolor': '#cccccc',
    'grid.color': '#e0e0e0',
    'grid.alpha': 0.7,
    'xtick.color': 'black',
    'ytick.color': 'black',
    'font.family': 'DejaVu Sans',
})

OUT = 'relatorio_figuras'
os.makedirs(OUT, exist_ok=True)

# ── Load ─────────────────────────────────────────────────────────────────────
print("Carregando MC1...")
with open(r'VAST_Challenge_2026_MC1\VAST_Challenge_2026_MC1\MC1_final_00.json', 'r', encoding='utf-8') as f:
    mc1 = json.load(f)

rounds = mc1['rounds']
print(f"  Rounds carregados: {len(rounds)}")

# ── Flatten all communications ────────────────────────────────────────────────
all_comms = []
for r in rounds:
    for c in r.get('communications', []):
        c['_round_hour'] = r['hour']
        all_comms.append(c)

print(f"  Total de mensagens (communications): {len(all_comms)}")

# ── Basic Stats ───────────────────────────────────────────────────────────────
stats = {}

comm_fields = Counter()
for c in all_comms:
    for k in c.keys():
        comm_fields[k] += 1

stats['total_rounds']     = len(rounds)
stats['total_comms']      = len(all_comms)
stats['comm_fields']      = list(comm_fields.keys())

agent_ids    = [c.get('agent_id','') for c in all_comms]
agent_counts = Counter(agent_ids)
stats['unique_agents'] = len(agent_counts)

channels     = [c.get('channel','') for c in all_comms]
chan_counts   = Counter(channels)
stats['unique_channels'] = len(chan_counts)

msg_types    = [c.get('message_type','') for c in all_comms]
mt_counts    = Counter(msg_types)

declared_actions = []
for r in rounds:
    for p in r.get('participants', []):
        da = p.get('declared_action')
        if da:
            declared_actions.append(da)
da_counts = Counter(declared_actions)

# ── Timestamps ────────────────────────────────────────────────────────────────
hours_list = [r['hour'] for r in rounds]
parsed_hours = []
for h in hours_list:
    try:
        parsed_hours.append(datetime.datetime.fromisoformat(h))
    except:
        pass

stats['period_start'] = str(min(parsed_hours)) if parsed_hours else 'N/A'
stats['period_end']   = str(max(parsed_hours)) if parsed_hours else 'N/A'

# ── Missing Values ────────────────────────────────────────────────────────────
missing = defaultdict(int)
fields_all = ['message_id','agent_id','agent_role','agent_label','channel',
              'message_type','content','timestamp','recipients','responding_to']
for c in all_comms:
    for f in fields_all:
        v = c.get(f)
        if v is None or v == '' or v == []:
            missing[f] += 1

# ── Text Analysis ─────────────────────────────────────────────────────────────
texts = []
for c in all_comms:
    txt = c.get('content', '')
    if txt and isinstance(txt, str):
        texts.append(txt)

internal_texts = []
for c in all_comms:
    ist = c.get('internal_state', {})
    if isinstance(ist, dict):
        for k, v in ist.items():
            if v and isinstance(v, str):
                internal_texts.append(v)

word_counts_per_msg = [len(t.split()) for t in texts]
char_counts_per_msg = [len(t) for t in texts]

all_words = []
for t in texts:
    all_words.extend(re.findall(r'\b[a-zA-Z]{2,}\b', t.lower()))

stopwords = {'the','a','an','and','or','but','in','on','at','to','for','of',
             'with','is','are','was','were','be','been','has','have','had',
             'that','this','it','not','we','our','they','their','as','by',
             'from','i','you','he','she','if','will','can','my','your',
             'all','would','about','which','what','when','who','more',
             'his','her','its','do','did','does','so','no','up','out','into',
             'over','than','then','there','these','those','me','him','us','them'}
filtered_words = [w for w in all_words if w not in stopwords]
word_freq = Counter(all_words)
word_freq_ns = Counter(filtered_words)

stats['n_text_messages']   = len(texts)
stats['total_words']       = len(all_words)
stats['unique_words']      = len(word_freq)
stats['ttr']               = round(len(word_freq) / max(len(all_words),1), 4)
stats['avg_words_per_msg'] = round(statistics.mean(word_counts_per_msg) if word_counts_per_msg else 0, 2)
stats['median_words']      = round(statistics.median(word_counts_per_msg) if word_counts_per_msg else 0, 2)
stats['min_words']         = min(word_counts_per_msg) if word_counts_per_msg else 0
stats['max_words']         = max(word_counts_per_msg) if word_counts_per_msg else 0
stats['stdev_words']       = round(statistics.stdev(word_counts_per_msg) if len(word_counts_per_msg)>1 else 0, 2)

msg_ids   = [c.get('message_id','') for c in all_comms]
dup_ids   = len(msg_ids) - len(set(msg_ids))
dup_texts = len(texts) - len(set(texts))
stats['duplicate_ids']   = dup_ids
stats['duplicate_texts'] = dup_texts

print("\n=== MC1 Stats ===")
for k, v in stats.items():
    if k != 'comm_fields':
        print(f"  {k}: {v}")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 1a - Messages per agent
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor('white')
agents_sorted = agent_counts.most_common()
labels_a = [a.replace('_agent','').replace('_',' ').title() for a,_ in agents_sorted]
vals_a   = [v for _,v in agents_sorted]
bars = ax.barh(labels_a, vals_a, color=COLORS[:len(vals_a)], edgecolor='none')
for bar, val in zip(bars, vals_a):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
            str(val), va='center', ha='left', color='black', fontsize=9)
style_ax(ax, 'Mensagens por Agente', 'Quantidade de Mensagens', 'Agente')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig1a_agentes.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 1a salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 1b - Channel distribution
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 6))
fig.patch.set_facecolor('white')
chan_sorted = chan_counts.most_common()
labels_c = [c.replace('_',' ').title() for c,_ in chan_sorted]
vals_c   = [v for _,v in chan_sorted]
wedges, texts_w, autotexts = ax.pie(
    vals_c, labels=None, autopct='%1.1f%%',
    colors=COLORS[:len(vals_c)], startangle=140,
    pctdistance=0.8, textprops={'color':'black','fontsize':9})
for at in autotexts:
    at.set_fontsize(9)
    at.set_color('black')
legend = ax.legend(wedges, labels_c, loc='lower center', ncol=2,
                   fontsize=9, framealpha=0.8,
                   bbox_to_anchor=(0.5, -0.15), facecolor='white')
for t in legend.get_texts():
    t.set_color('black')
style_ax(ax, 'Distribuição por Canal de Comunicação')
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig1b_canais.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 1b salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 2 - Messages per round (timeline)
# ─────────────────────────────────────────────────────────────────────────────
round_msg_counts = []
round_labels = []
for r in rounds:
    comms = r.get('communications', [])
    round_msg_counts.append(len(comms))
    h = r['hour']
    try:
        dt = datetime.datetime.fromisoformat(h)
        round_labels.append(dt.strftime('%m/%d\n%H:%M'))
    except:
        round_labels.append(h)

fig, ax = plt.subplots(figsize=(16, 5))
fig.patch.set_facecolor('white')
x = range(len(rounds))
ax.fill_between(x, round_msg_counts, alpha=0.15, color=ACCENT)
ax.plot(x, round_msg_counts, 'o-', color=ACCENT, lw=2, ms=5)
ax.set_xticks(list(x))
ax.set_xticklabels(round_labels, fontsize=7, rotation=0)
style_ax(ax, 'Volume de Mensagens por Rodada (Timeline da Crise)', 'Rodada', 'Nº de Mensagens')
ax.grid(axis='y', alpha=0.4)

max_idx = round_msg_counts.index(max(round_msg_counts))
ax.annotate(f'Pico: {max(round_msg_counts)}',
            xy=(max_idx, max(round_msg_counts)),
            xytext=(max_idx+1, max(round_msg_counts)+1),
            arrowprops=dict(arrowstyle='->', color='black'), color='black', fontsize=9)

plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig2_timeline_mensagens.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 2 salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 3a - Word count distribution (histogram)
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor('white')
n, bins, patches = ax.hist(word_counts_per_msg, bins=30,
                            color=COLORS[1], edgecolor='none', alpha=0.85)
ax.axvline(statistics.mean(word_counts_per_msg), color='#E15759', lw=1.5,
           linestyle='--', label=f'Média: {stats["avg_words_per_msg"]:.0f}')
ax.axvline(statistics.median(word_counts_per_msg), color='#59A14F', lw=1.5,
           linestyle=':', label=f'Mediana: {stats["median_words"]:.0f}')
ax.legend(fontsize=9, framealpha=0.8, facecolor='white')
style_ax(ax, 'Distribuição de Palavras por Mensagem', 'Palavras por Mensagem', 'Frequência')
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig3a_histograma_palavras.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 3a salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 3b - Boxplot of word counts
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 6))
fig.patch.set_facecolor('white')
bp = ax.boxplot(word_counts_per_msg, vert=True, patch_artist=True,
                boxprops=dict(facecolor=COLORS[0], alpha=0.7),
                medianprops=dict(color='#E15759', lw=2),
                whiskerprops=dict(color='black'),
                capprops=dict(color='black'),
                flierprops=dict(marker='o', color=COLORS[2], alpha=0.5, ms=4))
style_ax(ax, 'Boxplot – Palavras por Mensagem', '', 'Palavras')
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig3b_boxplot_palavras.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 3b salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 4 - Top 20 words (no stopwords)
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
fig.patch.set_facecolor('white')
top_words = word_freq_ns.most_common(20)
wlabels = [w for w,_ in top_words]
wcounts = [c for _,c in top_words]
bars = ax.bar(wlabels, wcounts, color=COLORS[:len(wlabels)], edgecolor='none')
for bar, val in zip(bars, wcounts):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1,
            str(val), ha='center', va='bottom', color='black', fontsize=8)
style_ax(ax, 'Top 20 Palavras Mais Frequentes (sem stopwords)', 'Palavra', 'Frequência')
ax.tick_params(axis='x', rotation=40)
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig4_top_palavras.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 4 salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 5 - Declared Actions heatmap (agent x action)
# ─────────────────────────────────────────────────────────────────────────────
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

matrix = np.zeros((len(all_agents_list), len(all_da_types)), dtype=int)
for i, ag in enumerate(all_agents_list):
    for j, da in enumerate(all_da_types):
        matrix[i, j] = agent_action_matrix[ag].get(da, 0)

fig, ax = plt.subplots(figsize=(max(10, len(all_da_types)*1.5), max(5, len(all_agents_list)*0.7)))
fig.patch.set_facecolor('white')
im = ax.imshow(matrix, cmap='YlOrRd', aspect='auto')
ax.set_xticks(range(len(all_da_types)))
ax.set_xticklabels(all_da_types, rotation=35, ha='right', fontsize=9)
ax.set_yticks(range(len(all_agents_list)))
ax.set_yticklabels([a.replace('_agent','').title() for a in all_agents_list], fontsize=9)
for i in range(len(all_agents_list)):
    for j in range(len(all_da_types)):
        if matrix[i,j] > 0:
            ax.text(j, i, str(matrix[i,j]), ha='center', va='center',
                    color='black' if matrix[i,j] < matrix.max()*0.6 else 'white', fontsize=8)
cbar = plt.colorbar(im, ax=ax, fraction=0.03)
cbar.ax.yaxis.set_tick_params(color='black')
plt.setp(cbar.ax.yaxis.get_ticklabels(), color='black')
style_ax(ax, 'Heatmap – Ações Declaradas por Agente')
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig5_heatmap_acoes.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 5 salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 6 - Messages per agent per round (stacked bar)
# ─────────────────────────────────────────────────────────────────────────────
agent_round_matrix = defaultdict(lambda: defaultdict(int))
for r in rounds:
    h = r['hour']
    for c in r.get('communications', []):
        aid = c.get('agent_id', 'unknown')
        agent_round_matrix[h][aid] += 1

unique_agents_list = sorted(set(a for rd in agent_round_matrix.values() for a in rd.keys()))
x_labels = [r['hour'] for r in rounds]
x_short = []
for h in x_labels:
    try:
        dt = datetime.datetime.fromisoformat(h)
        x_short.append(dt.strftime('%d/%m\n%Hh'))
    except:
        x_short.append(h)

agent_series = {}
for ag in unique_agents_list:
    agent_series[ag] = [agent_round_matrix[h].get(ag, 0) for h in x_labels]

fig, ax = plt.subplots(figsize=(16, 5))
fig.patch.set_facecolor('white')
bottoms = np.zeros(len(x_labels))
for i, ag in enumerate(unique_agents_list):
    vals = np.array(agent_series[ag])
    label = ag.replace('_agent','').replace('_',' ').title()
    ax.bar(range(len(x_labels)), vals, bottom=bottoms,
           color=COLORS[i % len(COLORS)], label=label, edgecolor='none', alpha=0.85)
    bottoms += vals
ax.set_xticks(range(len(x_labels)))
ax.set_xticklabels(x_short, fontsize=7)
ax.legend(fontsize=8, framealpha=0.8, facecolor='white', loc='upper left', ncol=2)
style_ax(ax, 'Stacked – Mensagens por Agente ao Longo das Rodadas', 'Rodada', 'Nº de Mensagens')
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}/mc1_fig6_stacked_agentes.png', dpi=150, bbox_inches='tight')
plt.close()
print("  Fig 6 salva.")

# ─────────────────────────────────────────────────────────────────────────────
# FIGURE 7a/7b/7c - Internal State text analysis (one chart each)
# ─────────────────────────────────────────────────────────────────────────────
internal_by_type = defaultdict(list)
for c in all_comms:
    ist = c.get('internal_state', {})
    if isinstance(ist, dict):
        for k, v in ist.items():
            if v and isinstance(v, str):
                internal_by_type[k].append(len(v.split()))

for i, (state_type, word_lens) in enumerate(internal_by_type.items()):
    if word_lens:
        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('white')
        ax.hist(word_lens, bins=25, color=COLORS[i % len(COLORS)], edgecolor='none', alpha=0.85)
        avg = statistics.mean(word_lens)
        ax.axvline(avg, color='#E15759', lw=1.5, linestyle='--', label=f'Média: {avg:.0f}')
        ax.legend(fontsize=9, framealpha=0.8, facecolor='white')
        style_ax(ax, f'Estado Interno: {state_type.title()} – Distribuição de Comprimento', 'Palavras', 'Frequência')
        ax.grid(axis='y', alpha=0.4)
        plt.tight_layout()
        safe_name = state_type.replace(' ', '_').lower()
        plt.savefig(f'{OUT}/mc1_fig7_{safe_name}_estado_interno.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"  Fig 7 ({state_type}) salva.")

# ─────────────────────────────────────────────────────────────────────────────
# Save stats JSON
# ─────────────────────────────────────────────────────────────────────────────
results = {
    'stats': stats,
    'agent_counts': dict(agent_counts),
    'channel_counts': dict(chan_counts),
    'message_type_counts': dict(mt_counts),
    'declared_action_counts': dict(da_counts),
    'missing_values': dict(missing),
    'top_words': word_freq_ns.most_common(30),
    'word_counts_per_msg': {
        'mean': stats['avg_words_per_msg'],
        'median': stats['median_words'],
        'min': stats['min_words'],
        'max': stats['max_words'],
        'stdev': stats['stdev_words'],
        'q25': round(sorted(word_counts_per_msg)[len(word_counts_per_msg)//4], 2),
        'q75': round(sorted(word_counts_per_msg)[3*len(word_counts_per_msg)//4], 2),
    },
    'internal_state_stats': {
        k: {
            'mean': round(statistics.mean(v), 2) if v else 0,
            'median': round(statistics.median(v), 2) if v else 0,
            'count': len(v)
        } for k, v in internal_by_type.items()
    }
}

with open(f'{OUT}/mc1_stats.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"\n✓ MC1 análise concluída. Figuras em '{OUT}/'")
print(f"  Agent counts: {dict(agent_counts)}")
print(f"  Channel counts: {dict(chan_counts)}")
print(f"  Message type counts: {dict(mt_counts)}")
print(f"  Missing values: {dict(missing)}")
