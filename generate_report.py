import json
import os
import base64

def image_to_base64(filepath):
    try:
        with open(filepath, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
            return f"data:image/png;base64,{encoded_string}"
    except Exception as e:
        print(f"Error loading image {filepath}: {e}")
        return ""

# Load stats
try:
    with open('relatorio_figuras/mc1_stats.json', encoding='utf-8') as f:
        mc1 = json.load(f)
except:
    mc1 = {}

try:
    with open('relatorio_figuras/mc2_stats.json', encoding='utf-8') as f:
        mc2 = json.load(f)
except:
    mc2 = {}

# Images Base64
img_mc1 = {
    'fig1a': image_to_base64('relatorio_figuras/mc1_fig1a_agentes.png'),
    'fig1b': image_to_base64('relatorio_figuras/mc1_fig1b_canais.png'),
    'fig2': image_to_base64('relatorio_figuras/mc1_fig2_timeline_mensagens.png'),
    'fig3a': image_to_base64('relatorio_figuras/mc1_fig3a_histograma_palavras.png'),
    'fig3b': image_to_base64('relatorio_figuras/mc1_fig3b_boxplot_palavras.png'),
    'fig4': image_to_base64('relatorio_figuras/mc1_fig4_top_palavras.png'),
    'fig5': image_to_base64('relatorio_figuras/mc1_fig5_heatmap_acoes.png'),
    'fig6': image_to_base64('relatorio_figuras/mc1_fig6_stacked_agentes.png'),
    'fig7a': image_to_base64('relatorio_figuras/mc1_fig7_deliberating_estado_interno.png'),
    'fig7b': image_to_base64('relatorio_figuras/mc1_fig7_reacting_estado_interno.png'),
    'fig7c': image_to_base64('relatorio_figuras/mc1_fig7_rationalizing_estado_interno.png')
}

img_mc2 = {
    'fig1a': image_to_base64('relatorio_figuras/mc2_fig1a_frequencia_eventos.png'),
    'fig1b': image_to_base64('relatorio_figuras/mc2_fig1b_proporcao_eventos.png'),
    'fig2a': image_to_base64('relatorio_figuras/mc2_fig2a_eventos_por_dia.png'),
    'fig2b': image_to_base64('relatorio_figuras/mc2_fig2b_eventos_por_hora.png'),
    'fig3a': image_to_base64('relatorio_figuras/mc2_fig3a_participantes_ativos.png'),
    'fig3b': image_to_base64('relatorio_figuras/mc2_fig3b_tipos_participante.png'),
    'fig4a': image_to_base64('relatorio_figuras/mc2_fig4a_departamentos.png'),
    'fig4b': image_to_base64('relatorio_figuras/mc2_fig4b_cargos.png'),
    'fig5': image_to_base64('relatorio_figuras/mc2_fig5_top_palavras_details.png'),
    'fig6': image_to_base64('relatorio_figuras/mc2_fig6_evolucao_tipos.png'),
    'fig7': image_to_base64('relatorio_figuras/mc2_fig7_heatmap_atividade.png'),
    'fig8': image_to_base64('relatorio_figuras/mc2_fig8_missing.png')
}

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Primeiro Contato - VAST Challenge 2026 (MC1 e MC2)</title>
    <style>
        :root {{
            --bg-color: #f8f9fa;
            --text-color: #212529;
            --card-bg: #ffffff;
            --accent: #0056b3;
            --accent-hover: #004494;
            --border: #dee2e6;
            --highlight: #d9534f;
            --shadow: rgba(0, 0, 0, 0.08);
        }}
        body {{
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            line-height: 1.7;
            margin: 0;
            padding: 0;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 30px 20px;
        }}
        header {{
            text-align: center;
            padding: 40px 0;
            border-bottom: 2px solid var(--accent);
            margin-bottom: 40px;
            background-color: var(--card-bg);
            border-radius: 8px;
            box-shadow: 0 4px 12px var(--shadow);
        }}
        h1, h2, h3, h4 {{
            color: #1a1a1a;
            font-weight: 600;
        }}
        h1 {{ font-size: 2.5em; margin-bottom: 10px; color: var(--accent); }}
        h2 {{ font-size: 1.8em; border-bottom: 2px solid var(--border); padding-bottom: 10px; margin-top: 40px; color: var(--accent); }}
        h3 {{ font-size: 1.4em; margin-top: 30px; color: #343a40; }}
        .card {{
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 4px 12px var(--shadow);
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            background: var(--card-bg);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 6px var(--shadow);
        }}
        th, td {{
            padding: 14px 15px;
            text-align: left;
            border-bottom: 1px solid var(--border);
        }}
        th {{
            background-color: #f1f3f5;
            color: #495057;
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.85em;
            letter-spacing: 0.5px;
        }}
        tr:hover {{ background-color: #f8f9fa; }}
        .grid-2 {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }}
        .img-container {{
            text-align: center;
            margin: 30px 0;
            background: #ffffff;
            padding: 20px;
            border-radius: 8px;
            border: 1px solid var(--border);
            box-shadow: 0 2px 8px var(--shadow);
        }}
        .img-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 4px;
            margin-bottom: 15px;
        }}
        .caption {{
            font-size: 0.95em;
            color: #6c757d;
            margin-top: 12px;
            font-style: italic;
            border-top: 1px solid var(--border);
            padding-top: 10px;
        }}
        .metric-box {{
            background: #e9ecef;
            border-left: 5px solid var(--accent);
            padding: 20px;
            margin: 10px 0;
            border-radius: 0 6px 6px 0;
        }}
        .metric-value {{
            font-size: 2.2em;
            font-weight: bold;
            color: var(--accent);
            line-height: 1.1;
            margin-bottom: 5px;
        }}
        .metric-label {{
            font-size: 0.95em;
            text-transform: uppercase;
            color: #495057;
            font-weight: 600;
        }}
        ul li {{ margin-bottom: 10px; line-height: 1.6; }}
        p {{ margin-bottom: 15px; font-size: 1.05em; }}
        .highlight {{ color: var(--highlight); font-weight: bold; }}
        .tag {{
            display: inline-block;
            padding: 3px 8px;
            border-radius: 4px;
            background-color: #e9ecef;
            font-size: 0.85em;
            font-weight: 600;
            color: #495057;
        }}
    </style>
</head>
<body>

<div class="container">
    <header>
        <h1>Relatório de Primeiro Contato com Bases de Dados</h1>
        <p style="font-size: 1.2em; color: #6c757d;">VAST Challenge 2026 - Mini-Challenges 1 e 2</p>
        <p style="font-weight: bold;">Autor: Hiago Silva</p>
    </header>

    <div class="card">
        <h2>1. Identificação Geral da Base de Dados</h2>
        <p>Este relatório apresenta a análise exploratória inicial das bases de dados do VAST Challenge 2026, com foco na empresa <strong>TenantThread</strong> e nos eventos anômalos que resultaram em um incidente de segurança e relações públicas.</p>
        <p>As bases de dados estão divididas em dois cenários complementares (MC1 e MC2), cada uma fornecendo uma perspectiva diferente estrutural e analítica sobre as atividades da empresa durante o período analisado.</p>
        
        <table>
            <tr>
                <th>Base</th>
                <th>Nome do Arquivo</th>
                <th>Formato</th>
                <th>Tamanho Estimado</th>
                <th>Descrição Inicial</th>
            </tr>
            <tr>
                <td><strong>MC1</strong></td>
                <td>MC1_final_00.json</td>
                <td>JSON</td>
                <td>~987 KB</td>
                <td>Contém dados sobre comunicações durante uma crise corporativa simulada. A base detalha a interação entre 7 agentes de IA que atuam como funcionários da TenantThread, gerenciando a crise durante duas semanas.</td>
            </tr>
            <tr>
                <td><strong>MC2</strong></td>
                <td>MC2 data.json<br>org_chart.json</td>
                <td>JSON</td>
                <td>~70.2 MB<br>19 KB</td>
                <td>Consiste em logs operacionais extraídos dos servidores internos da empresa, incluindo acessos a arquivos, envio de e-mails, acessos físicos (catracas) e tarefas de sistema. Inclui também o organograma corporativo.</td>
            </tr>
        </table>
    </div>

    <!-- SEÇÃO MC1 -->
    <div style="margin-top: 60px;">
        <h1 style="color: #0056b3; border-bottom: 2px solid #0056b3;">PARTE I: Análise do MC1 (Comunicação de Agentes)</h1>
        
        <div class="card">
            <h2>2. Estrutura dos Dados (MC1)</h2>
            <div class="grid-2">
                <div class="metric-box">
                    <div class="metric-value">{mc1.get('stats', dict()).get('total_comms', 0)}</div>
                    <div class="metric-label">Registros de Comunicação (Linhas)</div>
                </div>
                <div class="metric-box">
                    <div class="metric-value">{mc1.get('stats', dict()).get('total_rounds', 0)}</div>
                    <div class="metric-label">Rodadas (Rounds)</div>
                </div>
            </div>
            <p>O arquivo MC1 possui estrutura aninhada, onde o nível principal é composto por <code>rounds</code>. Cada rodada representa uma hora e contém o contexto do ambiente (fatos e notícias) e as <code>agent_outputs</code> (comunicações). A unidade de análise nesta fase é a <strong>mensagem ou comunicação individual</strong> extraída destas rodadas.</p>
            
            <h3>Dicionário de Variáveis (Comunicações)</h3>
            <table>
                <tr><th>Nome da Variável</th><th>Tipo</th><th>Descrição</th></tr>
                <tr><td><span class="tag">message_id</span></td><td>Textual</td><td>Identificador único da mensagem.</td></tr>
                <tr><td><span class="tag">agent_id</span></td><td>Categórica</td><td>A identidade do agente emissor (ex: <em>legal_agent</em>, <em>quality_agent</em>).</td></tr>
                <tr><td><span class="tag">channel</span></td><td>Categórica</td><td>O canal em que a mensagem foi enviada (ex: chat individual, huddle).</td></tr>
                <tr><td><span class="tag">message_type</span></td><td>Categórica</td><td>Classificação da mensagem (broadcast, resposta 1x1, ação, etc.).</td></tr>
                <tr><td><span class="tag">content</span></td><td>Textual</td><td>O conteúdo da mensagem gerada pelo agente.</td></tr>
                <tr><td><span class="tag">internal_state</span></td><td>Objeto/Texto</td><td>Processos lógicos do agente antes da tomada de decisão (ex: deliberating, reacting).</td></tr>
                <tr><td><span class="tag">_round_hour</span></td><td>Temporal</td><td>O Timestamp ISO ("YYYY-MM-DD HH:MM:SS") correspondente à rodada.</td></tr>
            </table>
        </div>

        <div class="card">
            <h2>3. Verificação de Qualidade (MC1)</h2>
            <p>Por se tratar de um dataset sintético, a qualidade dos dados é consistente, sem as irregularidades frequentemente encontradas em logs gerados por usuários humanos.</p>
            <ul>
                <li><strong>Valores Faltantes:</strong> A verificação confirmou a presença de todos os campos principais (como ID do remetente, conteúdo e canal). As colunas que apresentam valores naturalmente faltantes são <code>responding_to</code> e <code>recipients</code>. Isso é esperado, pois mensagens iniciais não respondem a tópicos anteriores, e comunicados gerais podem não especificar destinatários diretos.</li>
                <li><strong>Registros Duplicados:</strong> Não há identificadores de mensagens duplicados. Foram encontrados <strong>{mc1.get('stats', dict()).get('duplicate_texts', 0)} registros de textos idênticos</strong>, decorrentes de respostas ou publicações padronizadas pelos agentes, não constituindo erro de captura.</li>
                <li><strong>Formatação:</strong> Os timestamps estão normalizados no padrão ISO e não foram detectados problemas de codificação de texto.</li>
            </ul>
        </div>

        <div class="card">
            <h2>4. Estatísticas e Métricas Textuais (MC1)</h2>
            <p>O MC1 é predominantemente textual. As estatísticas a seguir apresentam métricas sobre o vocabulário e a extensão das mensagens, refletindo a estrutura das comunicações simuladas.</p>
            
            <div class="grid-2">
                <table style="margin: 0;">
                    <tr><th>Métrica Geral</th><th>Valor</th></tr>
                    <tr><td>Total de Mensagens</td><td>{mc1.get('stats', dict()).get('n_text_messages', 0)}</td></tr>
                    <tr><td>Total de Palavras</td><td>{mc1.get('stats', dict()).get('total_words', 0)}</td></tr>
                    <tr><td>Vocabulário Único</td><td>{mc1.get('stats', dict()).get('unique_words', 0)}</td></tr>
                    <tr><td>Razão Tipo-Token (TTR)</td><td>{mc1.get('stats', dict()).get('ttr', 0)}</td></tr>
                </table>
                <table style="margin: 0;">
                    <tr><th>Extensão (Palavras)</th><th>Valor</th></tr>
                    <tr><td>Média por Mensagem</td><td>{mc1.get('stats', dict()).get('avg_words_per_msg', 0)}</td></tr>
                    <tr><td>Mediana</td><td>{mc1.get('stats', dict()).get('median_words', 0)}</td></tr>
                    <tr><td>Desvio Padrão</td><td>{mc1.get('stats', dict()).get('stdev_words', 0)}</td></tr>
                    <tr><td>Amplitude (Mín.-Máx.)</td><td>{mc1.get('stats', dict()).get('min_words', 0)} até {mc1.get('stats', dict()).get('max_words', 0)}</td></tr>
                </table>
            </div>
            
            <p><strong>Interpretação:</strong> O valor da Razão Tipo-Token (TTR) indica um nível comum de diversidade lexical em comunicações. O comprimento médio das mensagens ({mc1.get('stats', dict()).get('avg_words_per_msg', 0)} palavras) sugere interações estruturadas, como análises e posicionamentos oficiais, em vez de mensagens informais breves.</p>
        </div>

        <div class="card">
            <h2>5. Variáveis Categóricas e Relações (MC1)</h2>
            <div class="img-container">
                <img src="{img_mc1['fig1a']}" alt="Mensagens por Agente">
                <img src="{img_mc1['fig1b']}" alt="Distribuição por Canal">
                <div class="caption">Figura 1: Distribuição das mensagens por agente (acima) e proporção de utilização dos canais (abaixo).</div>
            </div>
            <p><strong>Análise por Agente e Canal:</strong> O agente jurídico (<code>legal_agent</code>) concentra o maior volume de comunicações, o que alinha-se a um cenário de crise com potenciais implicações de conformidade (compliance). Observa-se também que a maioria das interações ocorreu no canal principal de discussão da crise (<code>comms_huddle</code>), sendo mensagens individuais e canais públicos menos frequentes.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig5']}" alt="Ações Declaradas por Agente">
                <div class="caption">Figura 5: Heatmap das ações declaradas por agente em cada rodada.</div>
            </div>
            <p><strong>Ações dos Agentes:</strong> A principal atividade registrada é o monitoramento (<code>MONITORING</code>), indicando que as equipes acompanharam a situação na maior parte do tempo. Quando ocorrem interações de decisão (como <code>POSTED_ON_FLEX</code> ou <code>APPROVE_DRAFT</code>), elas partem majoritariamente das equipes de relações públicas e liderança corporativa.</p>
        </div>

        <div class="card">
            <h2>6 e 7. Análise Temporal e Frequência de Palavras (MC1)</h2>
            <div class="metric-box" style="margin-bottom: 20px;">
                <div class="metric-label">Período de Análise (MC1)</div>
                <div class="metric-value" style="color: var(--accent);">{mc1.get('stats', dict()).get('period_start', '')} até {mc1.get('stats', dict()).get('period_end', '')}</div>
            </div>
            
            <div class="img-container">
                <img src="{img_mc1['fig2']}" alt="Timeline de Mensagens">
                <div class="caption">Figura 2: Série temporal do volume de mensagens geradas pelos agentes por rodada.</div>
            </div>
            <p><strong>Padrões Temporais:</strong> A atividade ao longo do tempo apresenta picos pontuais atrelados a novos eventos simulados, como repercussões e respostas a acontecimentos externos. Um destes picos de comunicação apresentou mais de 60 mensagens em uma única hora.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig4']}" alt="Top Palavras">
                <div class="caption">Figura 4: Frequência das palavras mais utilizadas no conteúdo das mensagens.</div>
            </div>
            <p>Os termos mais frequentes confirmam o contexto, com destaques como <strong>"governance"</strong>, <strong>"legal"</strong>, <strong>"pr"</strong>, <strong>"tenantthread"</strong>, <strong>"data"</strong> e <strong>"audit"</strong>. Estes vocábulos indicam discussões focadas em governança de dados, auditoria, processos legais e gestão de imagem pública da organização.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig3a']}" alt="Distribuição de Comprimento - Histograma">
                <img src="{img_mc1['fig3b']}" alt="Distribuição de Comprimento - Boxplot">
                <div class="caption">Figura 3: Histograma e Boxplot demonstrando a variabilidade do comprimento (em palavras) das mensagens enviadas.</div>
            </div>
            <p><strong>Análise de Extensão:</strong> A visualização com Boxplot isola as mensagens com comprimentos muito acima da média (outliers). Uma verificação das amostras sugere que as mensagens mais extensas referem-se geralmente a rascunhos de comunicados de imprensa e análises jurídicas detalhadas.</p>
        </div>
    </div>

    <!-- SEÇÃO MC2 -->
    <div style="margin-top: 60px;">
        <h1 style="color: #d9534f; border-bottom: 2px solid #d9534f;">PARTE II: Análise do MC2 (Logs de Sistema Corporativo)</h1>
        
        <div class="card">
            <h2>2. Estrutura dos Dados (MC2)</h2>
            <div class="grid-2">
                <div class="metric-box" style="border-left-color: #d9534f;">
                    <div class="metric-value" style="color:#d9534f;">{mc2.get('stats', dict()).get('total_events', 0)}</div>
                    <div class="metric-label">Registros Totais de Eventos (Timeline)</div>
                </div>
                <div class="metric-box" style="border-left-color: #d9534f;">
                    <div class="metric-value" style="color:#d9534f;">{mc2.get('stats', dict()).get('org_nodes', 0)}</div>
                    <div class="metric-label">Funcionários no Organograma</div>
                </div>
            </div>
            <p>A base MC2 contém logs operacionais provenientes dos sistemas de TI da empresa, estruturados em linhas transacionais. Além disso, a base acompanha o arquivo <code>org_chart.json</code>, que mapeia a hierarquia e os departamentos corporativos.</p>
            
            <h3>Dicionário de Variáveis (Eventos)</h3>
            <table>
                <tr><th>Nome da Variável</th><th>Tipo</th><th>Descrição</th></tr>
                <tr><td><span class="tag">id</span></td><td>Numérica</td><td>Identificador sequencial único do evento.</td></tr>
                <tr><td><span class="tag">when</span></td><td>Temporal</td><td>O Unix Timestamp (em segundos) em que a ação ocorreu.</td></tr>
                <tr><td><span class="tag">short_name</span></td><td>Categórica</td><td>Tipo da ação executada (ex: <em>read_file</em>, <em>access_email</em>).</td></tr>
                <tr><td><span class="tag">parties</span></td><td>Lista</td><td>Participantes ou subsistemas relacionados à operação.</td></tr>
                <tr><td><span class="tag">details</span></td><td>Objeto</td><td>Informações complementares do evento (ex: localização de um arquivo ou texto de e-mail).</td></tr>
            </table>
        </div>

        <div class="card">
            <h2>3. Qualidade e Integridade dos Dados (MC2)</h2>
            <div class="img-container">
                <img src="{img_mc2['fig8']}" alt="Missing Data MC2">
                <div class="caption">Figura 8: Porcentagem de valores ausentes (missing values) detectados por campo no MC2.</div>
            </div>
            <p><strong>Qualidade Geral:</strong> O preenchimento das colunas primárias (ID, data e categoria) está completo para todos os registros. Apenas a coluna <code>details</code> apresenta ausência de dados em cerca de 20% dos eventos. Isto não indica falha de armazenamento, dado que ações com interações físicas (como uso de credencial no prédio em <code>check_in</code> ou <code>enter_room</code>) não geram atributos adicionais em texto no sistema.</p>
            <p>Nos textos capturados em e-mails e arquivos, foram encontrados caracteres escapados e formatações parciais, aspectos que necessitam de tratamento prévio ao se aplicar ferramentas de análise textual profunda.</p>
        </div>

        <div class="card">
            <h2>4 e 5. Estatística Descritiva e Categorias (MC2)</h2>
            <div class="img-container">
                <img src="{img_mc2['fig1a']}" alt="Frequência dos Tipos de Evento">
                <img src="{img_mc2['fig1b']}" alt="Top 8 Tipos de Evento">
                <div class="caption">Figura 1: Frequência absoluta e proporção das categorias de ações registradas (short_name).</div>
            </div>
            <p><strong>Composição de Ações:</strong> O fluxo contínuo de comunicações internas e rotinas corporativas representa a maior parte dos dados. Interações como checagem de e-mails (<code>check_email</code>), leitura de arquivos (<code>read_file</code>) e criação de tarefas geram aproximadamente 60% das atividades gerais. Ações atípicas ligadas a publicações externas (ex: <code>saidit_post</code>) correspondem a eventos com baixa frequência, registrando menos de 400 ocorrências, o que auxilia na distinção de eventos incomuns.</p>
        </div>

        <div class="card">
            <h2>6 e 7. Análise Temporal (MC2)</h2>
            <div class="metric-box" style="margin-bottom: 20px; border-left-color: #d9534f;">
                <div class="metric-label">Período de Análise</div>
                <div class="metric-value" style="color:#d9534f; font-size: 1.8em;">{mc2.get('stats', dict()).get('period_start', '')} a {mc2.get('stats', dict()).get('period_end', '')} <br><span style="font-size:0.6em; color:#6c757d;">({mc2.get('stats', dict()).get('duration_days', 0)} dias rastreados)</span></div>
            </div>
            
            <div class="img-container">
                <img src="{img_mc2['fig2a']}" alt="Timeline MC2 - Dias">
                <img src="{img_mc2['fig2b']}" alt="Timeline MC2 - Horas">
                <div class="caption">Figura 2: Volume diário de eventos e agregação por hora do dia.</div>
            </div>
            <p><strong>Comportamento Temporal:</strong> Os dados evidenciam um ciclo semanal característico de ambientes corporativos, apresentando queda no volume de ações durante os finais de semana. Adicionalmente, constata-se um aumento no volume de logs por volta do dia 17 de maio de 2046. O gráfico por horas atesta que o sistema operou predominantemente em horário comercial. Registros excepcionais, como a publicação externa registrada às 04:21 AM, destacam-se como outliers relevantes dadas as poucas operações conduzidas durante a madrugada.</p>
            
            <div class="img-container">
                <img src="{img_mc2['fig7']}" alt="Heatmap Atividade">
                <div class="caption">Figura 7: Mapa de calor cruzando participantes com maior frequência de ações e as horas do dia correspondentes.</div>
            </div>
            <p>O heatmap ajuda a diferenciar perfis sistêmicos — agentes ou automações que operam ininterruptamente — de usuários tradicionais que se alinham ao horário de trabalho convencional.</p>
        </div>

        <div class="card">
            <h2>8 e 9. Redes e Organograma (MC2)</h2>
            <div class="img-container">
                <img src="{img_mc2['fig3a']}" alt="Participantes Mais Ativos">
                <img src="{img_mc2['fig3b']}" alt="Tipos de Participantes">
                <div class="caption">Figura 3: Entidades com maior número de registros isolados e distribuição de tipos de usuários.</div>
            </div>
            <p><strong>Participantes e Automações:</strong> Uma parte considerável (próxima a 50%) dos registros originou-se de bots (<code>Agent/person</code>) associados aos usuários, apontando para rotinas de delegação frequentes. O componente interno de infraestrutura <code>system:file_system</code> registrou o maior volume pontual, refletindo movimentações automáticas em segundo plano.</p>
            
            <div class="img-container">
                <img src="{img_mc2['fig4a']}" alt="Departamentos do Organograma">
                <img src="{img_mc2['fig4b']}" alt="Cargos do Organograma">
                <div class="caption">Figura 4: Agrupamento de funcionários extraídos do arquivo org_chart.json por departamento e estrutura de cargo.</div>
            </div>
            <p><strong>Estrutura Hierárquica:</strong> O mapeamento identificou uma estrutura segmentada, onde diversos departamentos (ex: Residential App, Property Ops Console, Public Relations) atuam com times pequenos, variando em torno de três membros. Esta característica organizacional pode auxiliar no estudo dos fluxos de aprovação ou isolamento de informações (silos corporativos).</p>
        </div>
    </div>

    <!-- CONCLUSÃO GERAL -->
    <div class="card" style="margin-top: 50px; border-top: 5px solid #0056b3;">
        <h2 style="margin-top: 0;">10. Considerações Finais e Recomendações Analíticas</h2>
        
        <h3>Avaliação Macro</h3>
        <p>A fase investigativa corrobora que os datasets (MC1 e MC2) entregam visões dispares de um mesmo escopo. A base MC1 requer a aplicação de ferramentas de Processamento de Linguagem Natural (NLP) para compor a análise das discussões estratégicas e relatórios da equipe responsável pelo gerenciamento de imagem. Por outro lado, a base MC2 enquadra-se nos domínios de mineração de dados em logs e análise de grafos, o que demandará a correlação precisa de trilhas digitais para descobrir fluxos atípicos dentre o uso massivo da infraestrutura.</p>
        
        <h3>Limitações Notadas</h3>
        <ul>
            <li>No MC1, os registros de estado interno dos agentes apresentam-se com grande variação, com extensões que vão de declarações detalhadas a espaços nulos. Para identificar tendências unificadas a respeito do planejamento e ações futuras, ferramentas de sumarização textual deverão ser utilizadas com cautela.</li>
            <li>No MC2, embora os metadados de atividades sejam robustos, a maioria do conteúdo literal gerado pelos funcionários (textos de e-mail, por exemplo) está ausente. Assim, a busca por anomalias dependerá das relações nos metadados (como datas incomuns, conexões atípicas) e no suporte da base do organograma (<code>org_chart.json</code>).</li>
        </ul>
        
        <h3>Próximos Passos Sugeridos</h3>
        <ol>
            <li><strong>Reconstrução em Rede dos Eventos (MC2):</strong> Modelar as conexões utilizando os campos remetente (<code>from</code>) e destinatário (<code>to</code>) para observar a rede de troca de mensagens. Associar os fluxos observados aos departamentos documentados no organograma ajuda na visualização das distâncias comunicacionais.</li>
            <li><strong>Filtro Temporal de Eventos (MC2):</strong> Selecionar o intervalo crítico associado aos logs efetuados em madrugadas, bem como ocorrências publicadas no período sensível (ex: dia 17 de maio, próximo às 04:21 AM). Identificar todos os registros deste espectro e seus respectivos envolvidos.</li>
            <li><strong>Cruzamento Cronológico Integrado:</strong> Elaborar um quadro de referências unificando as interações registradas no sistema (MC2) com o avanço da pauta e da comunicação corporativa gerida pelos agentes no evento da crise (MC1), possibilitando formar a cadeia descritiva sobre a causa e suas respectivas deliberações.</li>
        </ol>
    </div>
</div>

</body>
</html>
"""

with open("Relatorio_Primeiro_Contato_MC1_MC2.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Relatório HTML gerado com sucesso!")
