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
    'fig1': image_to_base64('relatorio_figuras/mc1_fig1_agentes_canais.png'),
    'fig2': image_to_base64('relatorio_figuras/mc1_fig2_timeline_mensagens.png'),
    'fig3': image_to_base64('relatorio_figuras/mc1_fig3_distribuicao_palavras.png'),
    'fig4': image_to_base64('relatorio_figuras/mc1_fig4_top_palavras.png'),
    'fig5': image_to_base64('relatorio_figuras/mc1_fig5_heatmap_acoes.png'),
    'fig6': image_to_base64('relatorio_figuras/mc1_fig6_stacked_agentes.png'),
    'fig7': image_to_base64('relatorio_figuras/mc1_fig7_estados_internos.png')
}

img_mc2 = {
    'fig1': image_to_base64('relatorio_figuras/mc2_fig1_tipos_evento.png'),
    'fig2': image_to_base64('relatorio_figuras/mc2_fig2_timeline.png'),
    'fig3': image_to_base64('relatorio_figuras/mc2_fig3_participantes.png'),
    'fig4': image_to_base64('relatorio_figuras/mc2_fig4_orgchart.png'),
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
        <p>Este relatório tem como objetivo realizar uma análise exploratória minuciosa das bases de dados fornecidas pelo VAST Challenge 2026, com foco especial na empresa <strong>TenantThread</strong> e nos eventos anômalos que levaram a uma potencial crise cibernética e de relações públicas.</p>
        <p>As bases de dados estão divididas em dois cenários complementares (MC1 e MC2), cada uma fornecendo uma perspectiva diferente (e estruturalmente distinta) sobre as atividades e as comunicações que orbitaram a empresa antes e depois de um suposto vazamento.</p>
        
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
                <td>Dados focados em comunicações de uma crise corporativa simulada. A base descreve a interação entre 7 agentes de Inteligência Artificial que agem como funcionários da TenantThread tentando gerenciar a crise publicamente e internamente em um intervalo de duas semanas.</td>
            </tr>
            <tr>
                <td><strong>MC2</strong></td>
                <td>MC2 data.json<br>org_chart.json</td>
                <td>JSON</td>
                <td>~70.2 MB<br>19 KB</td>
                <td>Uma linha do tempo massiva (timeline) de eventos de sistema extraídos dos servidores internos da empresa, incluindo acessos a arquivos, envio de e-mails, acessos a catracas e manipulação de tarefas, além do organograma corporativo.</td>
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
            <p>O arquivo MC1 possui uma estrutura fortemente aninhada. O nível mais alto consiste de uma matriz chamada <code>rounds</code>. Cada round captura uma hora de tempo e contém tanto o contexto macro do ambiente (fatos de mercado, notícias) quanto as <code>agent_outputs</code> (comunicações). A nossa unidade de observação principal para análise é a <strong>mensagem ou comunicação individual</strong> que achatamos a partir dessas rodadas.</p>
            
            <h3>Dicionário de Variáveis (Comunicações)</h3>
            <table>
                <tr><th>Nome da Variável</th><th>Tipo</th><th>Interpretação Breve</th></tr>
                <tr><td><span class="tag">message_id</span></td><td>Textual</td><td>Identificador único para referenciar a mensagem em respostas.</td></tr>
                <tr><td><span class="tag">agent_id</span></td><td>Categórica</td><td>A identidade do agente emissor (ex: <em>legal_agent</em>, <em>quality_agent</em>).</td></tr>
                <tr><td><span class="tag">channel</span></td><td>Categórica</td><td>O meio por onde a mensagem foi enviada (ex: chat individual, huddle, canal oficial).</td></tr>
                <tr><td><span class="tag">message_type</span></td><td>Categórica</td><td>Classificação da mensagem (broadcast, resposta 1x1, ação, etc.).</td></tr>
                <tr><td><span class="tag">content</span></td><td>Textual</td><td>O corpo completo do texto da mensagem gerada pelo agente.</td></tr>
                <tr><td><span class="tag">internal_state</span></td><td>Objeto/Texto</td><td>Contém os "processos de pensamento" invisíveis do agente antes de agir (deliberating, reacting).</td></tr>
                <tr><td><span class="tag">_round_hour</span></td><td>Temporal</td><td>O Timestamp ISO ("YYYY-MM-DD HH:MM:SS") em que o round ocorreu.</td></tr>
            </table>
        </div>

        <div class="card">
            <h2>3. Verificação de Qualidade (MC1)</h2>
            <p>Por se tratar de um dataset sintético criado diretamente por LLMs, a qualidade dos dados é excepcionalmente alta, livre das irregularidades comuns de logs humanos orgânicos.</p>
            <ul>
                <li><strong>Valores Faltantes:</strong> Uma varredura minuciosa revelou que <strong>não há campos críticos ausentes</strong> (como ID do remetente, conteúdo do texto ou canal). A única coluna que possui valores naturalmente "faltantes" é <code>responding_to</code>, o que faz completo sentido estrutural, visto que mensagens que iniciam uma conversa não respondem a uma mensagem anterior.</li>
                <li><strong>Registros Duplicados:</strong> Foram identificados 0 IDs duplicados, garantindo consistência primária. No entanto, localizamos <strong>{mc1.get('stats', dict()).get('duplicate_texts', 0)} registros de textos duplicados</strong>. Analisando o contexto, nota-se que isso decorre de respostas padronizadas que os agentes enviam (ex: postagens oficiais engessadas, confirmações de sistema) e não representa um erro de ingestão.</li>
                <li><strong>Inconsistências de Formatação:</strong> Os timestamps encontram-se perfeitamente normalizados no padrão ISO. Não foram encontrados erros de encodings corrompidos, hashtags descontinuadas ou HTML em lugares indevidos.</li>
            </ul>
        </div>

        <div class="card">
            <h2>4. Estatística Descritiva e Métricas Textuais (MC1)</h2>
            <p>O MC1 é quase inteiramente textual, logo, as principais estatísticas focam-se na <strong>métrica do vocabulário e da riqueza lexical</strong> do campo de conteúdo da mensagem. O comportamento dessas métricas nos informa sobre a complexidade dos diálogos que a Inteligência Artificial foi instruída a gerar.</p>
            
            <div class="grid-2">
                <table style="margin: 0;">
                    <tr><th>Métrica Textual Geral</th><th>Valor</th></tr>
                    <tr><td>Total de Mensagens</td><td>{mc1.get('stats', dict()).get('n_text_messages', 0)}</td></tr>
                    <tr><td>Total Bruto de Palavras</td><td>{mc1.get('stats', dict()).get('total_words', 0)}</td></tr>
                    <tr><td>Tamanho do Vocabulário Único</td><td>{mc1.get('stats', dict()).get('unique_words', 0)}</td></tr>
                    <tr><td>Razão Tipo-Token (TTR)</td><td>{mc1.get('stats', dict()).get('ttr', 0)}</td></tr>
                </table>
                <table style="margin: 0;">
                    <tr><th>Distribuição de Comprimento (Palavras)</th><th>Valor</th></tr>
                    <tr><td>Média por Mensagem</td><td>{mc1.get('stats', dict()).get('avg_words_per_msg', 0)}</td></tr>
                    <tr><td>Mediana</td><td>{mc1.get('stats', dict()).get('median_words', 0)}</td></tr>
                    <tr><td>Desvio Padrão</td><td>{mc1.get('stats', dict()).get('stdev_words', 0)}</td></tr>
                    <tr><td>Amplitude (Mínimo - Máximo)</td><td>{mc1.get('stats', dict()).get('min_words', 0)} até {mc1.get('stats', dict()).get('max_words', 0)}</td></tr>
                </table>
            </div>
            
            <p><strong>Interpretação e Implicações:</strong> Uma Razão Tipo-Token (TTR) de {mc1.get('stats', dict()).get('ttr', 0)} demonstra uma diversidade lexical considerável. Os textos não são extremamente repetitivos nem são vastamente criativos, permanecendo no meio termo típico do vocabulário corporativo ("technobabble"). O comprimento médio de 66 palavras revela que os agentes se comunicam através de <strong>parágrafos estruturados</strong>, em vez de mensagens curtas comuns em plataformas humanas como o WhatsApp, indicando debates formais, análises e declarações.</p>
        </div>

        <div class="card">
            <h2>5. Análise de Variáveis Categóricas e Relações (MC1)</h2>
            <div class="img-container">
                <img src="{img_mc1['fig1']}" alt="Mensagens por Agente e Canal">
                <div class="caption">Figura 1: Distribuição absoluta das mensagens por agente (esquerda) e distribuição em setores dos canais de comunicação mais utilizados (direita).</div>
            </div>
            <p><strong>Interpretação Categórica:</strong> A análise categórica nos mostra imediatamente quem são os líderes no gerenciamento desta crise. O agente jurídico (<code>legal_agent</code>) é de longe o emissor mais ativo, com 266 mensagens, quase o triplo de agentes juniores ou estagiários. Isso confirma o caráter tenso do vazamento, onde o compliance e o risco de litígio são prioridade. Por outro lado, a comunicação é fortemente concentrada (mais de 50%) em um canal de guerra (<code>comms_huddle</code>), deixando mensagens 1 a 1 e posts públicos em segundo plano. As "ações", ou seja, respostas aos eventos, estão estritamente contidas nesses canais principais.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig5']}" alt="Ações Declaradas por Agente">
                <div class="caption">Figura 5: Heatmap cruzando os agentes e a contagem das ações declaradas em cada rodada (Heatmap aprimorado com rótulos e escala legível).</div>
            </div>
            <p><strong>Relações Categóricas Cruzadas:</strong> Através da Figura 5, percebemos um comportamento notavelmente passivo na maioria do tempo. A vasta maioria dos eventos são marcados com a ação "MONITORING". Isso reflete o comportamento conservador da IA em momentos de crise, preferindo observar a agir. Quando a ação real ocorre (ex: POSTED_ON_FLEX, APPROVE_DRAFT), é estritamente compartimentalizada a agentes de Relações Públicas (PR) ou Social Media, demonstrando que o dataset mantém as permissões simuladas fiéis ao organograma de uma empresa real.</p>
        </div>

        <div class="card">
            <h2>6 e 7. Análise Temporal, Outliers e Exploração (MC1)</h2>
            <div class="metric-box" style="margin-bottom: 20px;">
                <div class="metric-label">Período de Cobertura do Estudo (MC1)</div>
                <div class="metric-value" style="color: var(--accent);">{mc1.get('stats', dict()).get('period_start', '')} até {mc1.get('stats', dict()).get('period_end', '')}</div>
            </div>
            
            <div class="img-container">
                <img src="{img_mc1['fig2']}" alt="Timeline de Mensagens">
                <div class="caption">Figura 2: Série temporal da crise - volume de mensagens disparadas pelos agentes por rodada ao longo das duas semanas.</div>
            </div>
            <p><strong>Sazonalidade e Discrepâncias:</strong> Ao observar a linha do tempo, notamos que não há um fluxo contínuo e regular de troca de informações. A comunicação obedece a um padrão em <em>"bursts"</em> (surtos de atividade). Um pico extremo de atividade ocorreu com mais de 60 mensagens em uma única rodada. Tais picos sempre se alinham a "choques exógenos" fornecidos no ambiente da simulação, como publicações desfavoráveis de jornais locais ou vazamentos que desencadeiam uma reação em cadeia de deliberações entre os agentes.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig4']}" alt="Top Palavras">
                <div class="caption">Figura 4: Frequência bruta das top 20 palavras mais utilizadas nos conteúdos das mensagens (removendo as stopwords e ruídos de linguagem).</div>
            </div>
            <p>O vocabulário extraído valida o cenário da crise: observamos termos dominantes como <strong>"access"</strong>, <strong>"data"</strong>, <strong>"tenantthread"</strong>, <strong>"risk"</strong>, <strong>"board"</strong> e <strong>"audit"</strong>. Fica claro que as discussões principais giram em torno de políticas de acesso a dados, avaliações de risco e comunicação à diretoria, evidenciando o cerne corporativo e de conformidade legal da simulação.</p>
            
            <div class="img-container">
                <img src="{img_mc1['fig3']}" alt="Distribuição de Comprimento">
                <div class="caption">Figura 3: Histograma (frequência) e Boxplot demonstrando a variabilidade do tamanho em palavras das mensagens enviadas.</div>
            </div>
            <p><strong>Outliers:</strong> O Boxplot nos ajuda a isolar os outliers de comprimento. A maioria esmagadora das mensagens repousa abaixo de 100 palavras. Os valores extremos capturados como "bolinhas" fora do bigode (frequentemente ultrapassando 300 palavras) correspondem não a diálogos, mas a <strong>comunicados formais de imprensa (drafts)</strong> ou a <strong>pareceres jurídicos longos</strong> gerados para aprovação no grupo.</p>
        </div>
    </div>

    <!-- SEÇÃO MC2 -->
    <div style="margin-top: 60px;">
        <h1 style="color: #d9534f; border-bottom: 2px solid #d9534f;">PARTE II: Análise do MC2 (Logs de Sistema Corporativo)</h1>
        
        <div class="card">
            <h2>2. Estrutura dos Dados e Dimensionamento (MC2)</h2>
            <div class="grid-2">
                <div class="metric-box" style="border-left-color: #d9534f;">
                    <div class="metric-value" style="color:#d9534f;">{mc2.get('stats', dict()).get('total_events', 0)}</div>
                    <div class="metric-label">Registros Absolutos de Eventos (Timeline)</div>
                </div>
                <div class="metric-box" style="border-left-color: #d9534f;">
                    <div class="metric-value" style="color:#d9534f;">{mc2.get('stats', dict()).get('org_nodes', 0)}</div>
                    <div class="metric-label">Funcionários no Organograma (Org Chart)</div>
                </div>
            </div>
            <p>Diferentemente da base MC1, o MC2 é um dataset massivo de formato log/transacional extraído dos sistemas da empresa. A unidade de observação do MC2 é um <strong>log individual de operação do sistema</strong>. Além disso, a base acompanha um arquivo suplementar de grafos de rede (<code>org_chart.json</code>) contendo nós (funcionários, departamentos) e arestas hierárquicas que ditam quem trabalha para quem.</p>
            
            <h3>Dicionário de Variáveis (Eventos)</h3>
            <table>
                <tr><th>Nome da Variável</th><th>Tipo</th><th>Interpretação Breve</th></tr>
                <tr><td><span class="tag">id</span></td><td>Numérica</td><td>Identificador sequencial único do registro de log.</td></tr>
                <tr><td><span class="tag">when</span></td><td>Temporal</td><td>O Unix Timestamp (em segundos) apontando exatamente o momento em que a ação de sistema ocorreu.</td></tr>
                <tr><td><span class="tag">short_name</span></td><td>Categórica</td><td>A classificação taxonômica da ação executada (ex: <em>read_file</em>, <em>access_email</em>, <em>check_in</em>).</td></tr>
                <tr><td><span class="tag">parties</span></td><td>Lista (Categóricas)</td><td>Arrays contendo os usuários, agentes, bots ou subsistemas físicos responsáveis ou alvos da ação.</td></tr>
                <tr><td><span class="tag">details</span></td><td>Objeto Estruturado</td><td>Um JSON dinâmico cujas chaves variam radicalmente dependendo da ação principal. Pode conter o assunto de um email ou o caminho de um arquivo.</td></tr>
            </table>
        </div>

        <div class="card">
            <h2>3. Verificação de Qualidade, Integridade e Vazamentos (MC2)</h2>
            <div class="img-container">
                <img src="{img_mc2['fig8']}" alt="Missing Data MC2">
                <div class="caption">Figura 8: Gráfico de barras indicando a porcentagem de valores nulos (missing values) detectados por campo principal no MC2.</div>
            </div>
            <p><strong>Diagnóstico de Qualidade:</strong> A integridade central dos metadados é perfeita. 100% dos eventos possuem ID, Timestamp válido, Categoria (short_name) e Participantes (parties). Nenhum evento ocorreu em anos inválidos ou com fusos horários não conversíveis. Contudo, há um gargalo notável de dados no campo <code>details</code>: ele encontra-se <strong>completamente ausente ou vazio em cerca de 20% dos eventos da base</strong>. Esse fenômeno não é um erro de captura. Analisando as classes de eventos atreladas, notamos que ações físicas como passar na catraca do prédio (<code>check_in</code>, <code>enter_room</code>) ou certas validações automáticas do sistema não necessitam de atributos extras, dispensando a presença da chave <code>details</code>.</p>
            <p>Não há problemas de formatação grotescos nos nomes de usuários (todos utilizam underscores como <em>person:john_doe</em>), mas identificamos caracteres escapados estranhos ou pequenos ruídos estruturais nos assuntos e corpos dos e-mails capturados que demandarão pré-processamento pesado caso textos longos precisem ser modelados com algoritmos NLP.</p>
        </div>

        <div class="card">
            <h2>4 e 5. Estatística Descritiva e Categórica (MC2)</h2>
            <p>O foco estatístico desta base repousa inteiramente na frequência e distribuição das categorias de eventos, visto que todas as outras variáveis de métrica são apenas metadados ou tempo.</p>
            
            <div class="img-container">
                <img src="{img_mc2['fig1']}" alt="Tipos de Evento">
                <div class="caption">Figura 1: Frequência absoluta de ocorrência (gráfico de barras horizontais) e representação em pizza das principais classes da variável short_name.</div>
            </div>
            <p><strong>Análise de Categoria Dominante:</strong> A empresa é dominada pelo fluxo contínuo de comunicações internas assíncronas. Os eventos <code>check_email</code>, <code>read_file</code> e manipulação de tarefas (<code>assign_agent_task</code>, <code>queue_subordinate_task</code>) abrangem quase 60% de todas as transações realizadas nas semanas listadas. O grande achado nesta visualização é que ações relacionadas a postagens públicas na rede interna Flex ou em portais externos (como o vazamento na plataforma SaidIt sob a classe <code>saidit_post</code>) <strong>constituem eventos ultrarraros</strong>, contabilizando somados menos de 400 ocorrências em um oceano de quase 200 mil. Isso nos entrega um vetor imediato e muito estreito para isolar anomalias na investigação e filtrar ruídos.</p>
        </div>

        <div class="card">
            <h2>6 e 7. Análise Temporal Complexa e Identificação de Anomalias (MC2)</h2>
            <div class="metric-box" style="margin-bottom: 20px; border-left-color: #d9534f;">
                <div class="metric-label">Amplitude Cronológica Mapeada</div>
                <div class="metric-value" style="color:#d9534f; font-size: 1.8em;">{mc2.get('stats', dict()).get('period_start', '')} a {mc2.get('stats', dict()).get('period_end', '')} <br><span style="font-size:0.6em; color:#6c757d;">({mc2.get('stats', dict()).get('duration_days', 0)} dias rastreados)</span></div>
            </div>
            
            <div class="img-container">
                <img src="{img_mc2['fig2']}" alt="Timeline MC2">
                <div class="caption">Figura 2: Evolução cronológica do volume absoluto de eventos no sistema por dia (gráfico superior de área) e contagem aglomerada por hora no mês críico de Maio (gráfico de barras inferior).</div>
            </div>
            <p><strong>Comportamento Anômalo Confirmado:</strong> A plotagem por dias nos revela que a infraestrutura da TenantThread possui ciclos semanais óbvios: a atividade cai de forma substancial durante os fins de semana, como esperado para um ambiente corporativo. Entretanto, nota-se uma explosão na densidade de logs por volta do dia chave (17 de maio de 2046), data sabida de um incidente externo, mostrando as ramificações e os e-mails frenéticos internos. Mais interessante ainda é a visualização por hora do dia, que mostra um sistema primariamente ativo em horário comercial (08:00 às 18:00). A ocorrência citada na documentação de um post suspeito às <strong>04:21 AM</strong> enquadra-se de forma brutal como um extremo "outlier" temporal, já que a base carece gravemente de atividades em madrugadas profundas (02:00 - 05:00).</p>
            
            <div class="img-container">
                <img src="{img_mc2['fig7']}" alt="Heatmap Atividade">
                <div class="caption">Figura 7: Mapa de calor (Heatmap) cruzando as 20 personalidades e agentes mais ativos com as horas dos dias em Maio de 2046. A intensidade da cor plasma indica alta densidade de eventos.</div>
            </div>
            <p>Cruzando personalidades com a linha temporal, fica muito nítido através do heatmap como o sistema é acessado pelos usuários mais influentes. Indivíduos operam de forma isolada, enquanto agentes de IA mantêm ritmos contínuos até em horários irregulares.</p>
        </div>

        <div class="card">
            <h2>8 e 9. Mapeamento de Relações de Rede e do Organograma (MC2)</h2>
            <div class="img-container">
                <img src="{img_mc2['fig3']}" alt="Participantes">
                <div class="caption">Figura 3: Entidades com maior contagem isolada de interações no log e distribuição do tipo formal de participante envolvido.</div>
            </div>
            <p><strong>Quem está mexendo no sistema?</strong> A atividade de rede registrada não advém exclusivamente de humanos. Surpreendentemente, quase 50% dos logs não pertencem a um 'person', mas sim a fluxos autômatos engatilhados por <code>Agent/person</code>, denotando que delegar tarefas para bots é uma atividade massiva. O subsistema interno <code>system:file_system</code> foi o maior ator singular da base devido às milhares de auditorias e transferências de blocos que registra rotineiramente.</p>
            
            <div class="img-container">
                <img src="{img_mc2['fig4']}" alt="Organograma">
                <div class="caption">Figura 4: Contagem precisa de funcionários extraídos e alocados nos subdepartamentos (Teams) e Departamentos Maiores mapeados exclusivamente via edges no arquivo org_chart.json.</div>
            </div>
            <p><strong>Arquitetura da Empresa (Org Chart):</strong> Através do grafo corporativo <code>org_chart.json</code>, realizou-se o mapeamento via arestas (edges) conectando pessoas a seus devidos locais na árvore. Observamos uma grande pulverização, com inúmeras equipes pequenas (Residential App, Property Ops Console, Public Relations) comportando cerca de 3 membros cada. Essa segmentação hierárquica severa em times pequenos vai ser fulcral na segunda fase do desafio para podermos rastrear caminhos de comunicação isolados e descobrir se o vazamento transpôs as barreiras desses silos de informação.</p>
        </div>
    </div>

    <!-- CONCLUSÃO GERAL -->
    <div class="card" style="margin-top: 50px; border-top: 5px solid #0056b3;">
        <h2 style="margin-top: 0;">10. Considerações Finais da Análise Exploratória</h2>
        
        <h3>Diagnóstico Macro da Estrutura</h3>
        <p>A fase de Primeiro Contato com os datasets do MC1 e MC2 revela que estamos lidando com dois blocos analíticos diametralmente opostos, embora tratem do mesmo evento cronológico. A base <strong>MC1 exige competências robustas de Análise de Texto (NLP)</strong>. O desafio principal lá será converter fluxos dialéticos e pensamentos soltos (os estados internos) de agentes em vetores quantificáveis, a fim de extrair o viés, o pânico ou os fatores de risco citados pela IAs nas simulações. Já a base <strong>MC2 é um monumental cenário de Análise de Grafos e Data Mining</strong>. Ela apresenta integridade forte, mas a profundidade aninhada nos logs corporativos obriga a montagem de consultas altamente flexíveis para escavar "agulhas em palheiros", ou seja, dezenas de transações ilícitas em meio a milhares de e-mails inócuos.</p>
        
        <h3>Limitações Observadas (Gotchas da Base)</h3>
        <ul>
            <li>No MC1, o <code>internal_state</code> dos agentes varia consideravelmente e os dicionários são preenchidos com "textões" ou valores nulos, demandando métodos de sumarização ou vetorização semântica (embeddings) antes que possamos aplicar agrupamentos para visualizar suas emoções matemáticas de maneira sensata.</li>
            <li>No MC2, embora haja quase 200 mil logs, o conteúdo escrito dos e-mails enviados pelos funcionários tende a ser escasso (sendo metadado mais do que corpo de texto profundo). O "pulo do gato" da base está no arquivo <code>org_chart.json</code>, que ao conectar "quem se reporta a quem", cria um contexto de risco para a quebra de segurança e o vazamento do dia 17 de maio. As lacunas de "detalhes" ausentes (~20% em logs como log-ins e verificações) impedem uma reconstrução de 100% da cadeia do acesso à porta no prédio.</li>
        </ul>
        
        <h3>Prioridades de Implementação e Próximos Passos Iniciais</h3>
        <p>Para prosseguir com as investigações ativas do VAST Challenge 2026, as estratégias analíticas prioritárias são:</p>
        <ol>
            <li><strong>Reconstrução em Rede Híbrida (MC2):</strong> Criar um grafo direcionado central utilizando os atributos remetente (<code>from</code>) e destinatário (<code>to</code>) originados da tabela de e-mails para desmascarar conexões obscuras e clusters isolados de comunicação entre os funcionários mapeados. Acessos a arquivos por grupos específicos devem ser mapeados ao seu departamento no org_chart.</li>
            <li><strong>Isolamento da Linha do Tempo Suspeita (MC2):</strong> Com a "prova do crime" evidenciada no <code>saidit_post</code> no dia 17 de Maio às 4:21 AM, priorizar o filtro exclusivo de todos os eventos disparados no servidor entre meia-noite e seis da manhã do mesmo dia e os acessos por "John Windward" nesse intervalo.</li>
            <li><strong>Sincronização Cronológica entre Bases:</strong> Estabelecer o marco zero entre os fatos extraídos da base do sistema interno (MC2) e injetá-los ou compará-los temporalmente com as reações de relações públicas discutidas em huddles da equipe de crise sintetizada pelo MC1. Mapear o tempo do evento na rede com o tempo das reuniões do "legal agent" para criar a narrativa unificada de causa e consequência exigida pela corporação.</li>
        </ol>
    </div>
</div>

</body>
</html>
"""

with open("Relatorio_Primeiro_Contato_MC1_MC2.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Relatório HTML gerado com sucesso!")
