"""Roteiro do vídeo: cenas, narração (legenda) e elementos visuais.

Fonte única do conteúdo: Resumo_CPC31_CPC48.pdf e Exercicios_resolvidos_CPC31_CPC48.pdf.
"""
from engine import (C, N, Box, Txt, Pill, Rect, Hi, Arrow, Line, Row, NumBox, TAcc, TEnt, TSaldo, Countdown,
                    Custom, Scene, table, journal, layout, font, draw_rich, text_height)

S31 = 'Bloco 1 · CPC 31 — Ativo mantido para venda'
S48 = 'Bloco 2 · CPC 48 — Instrumentos financeiros'
S3 = 'Bloco 3 · Estudo de caso integrado'
S4 = 'Bloco 4 · Pegadinhas de prova'
S5 = 'Mini-quiz'
S6 = 'Encerramento'

GAP = 24  # espaço vertical padrão entre cartões


def card(x, y, w, s=None, **kw):
    kw.setdefault('size', 30)
    return Box(x, y, w, None, s=s, **kw)


def alert_box(x, y, w, s, title=None, **kw):
    kw.setdefault('size', 29)
    return Box(x, y, w, None, s=s, title=title, fill=C['orange_bg'], border=C['orange'], bar=C['orange'],
               title_color=C['orange'], **kw)


def green_box(x, y, w, s, title=None, **kw):
    kw.setdefault('size', 30)
    return Box(x, y, w, None, s=s, title=title, fill=C['green_bg'], border=C['green'], title_color=C['green'], **kw)


def obs_box(x, y, w, s, title=None, **kw):
    kw.setdefault('size', 27)
    return Box(x, y, w, None, s=s, title=title, fill=C['blue_bg'], border=C['navy2'], bar=C['navy'], **kw)


def op(x, y, s):
    return Txt(x, y, s, size=64, weight='b', color=C['muted'], anim='fade')


def block_card(num, title, sub, narr, chapter):
    sc = Scene(kind='card', chapter=chapter, desc=f'Cartão de abertura do bloco {num}.')
    panel = Box(240, 280, 1440, 400, fill=C['navy'], border=C['navy'], r=30, anim='pop')
    t1 = Txt(240, 345, f'BLOCO {num}', size=34, color=(170, 196, 228, 255), weight='s', w=1440, align='center',
             anim='fade')
    t2 = Txt(290, 410, title, size=64, color=C['white'], weight='b', w=1340, align='center', lh=1.2)
    th = text_height(title, 64, 1340, 1.2, 'b')
    t3 = Txt(240, 410 + th + 40, sub, size=36, color=(205, 220, 240, 255), weight='m', w=1440, align='center')
    sc.b(narr, panel, (t1, 0.15), (t2, 0.3), (t3, 0.5), gap=0.8)
    return sc


def pills_centered(y, labels, size=28, gap=18, bg=None, fg=None):
    widths = []
    for lab in labels:
        _, ws, _ = layout(lab, size, None, weight='s')
        widths.append(max(ws) + 44)
    total = sum(widths) + gap * (len(labels) - 1)
    x = (1920 - total) / 2
    out = []
    for lab, w in zip(labels, widths):
        out.append(Pill(x, y, lab, size=size, bg=bg or C['navy'], fg=fg or C['white']))
        x += w + gap
    return out


SCENES = []


def add(sc):
    SCENES.append(sc)
    return sc


# ============================================================ ABERTURA
sc = add(Scene(kind='card', chapter='Abertura', desc='Título do vídeo, as duas normas e o plano da aula.'))
t_main = Txt(0, 170, 'CPC 31 e CPC 48', size=104, weight='b', color=C['navy'], w=1920, align='center', anim='fade')
t_sub = Txt(0, 320, 'Ativo mantido para venda  ·  Instrumentos financeiros', size=44, weight='m', w=1920,
            align='center')
t_cur = Txt(0, 392, 'Contabilidade Avançada II · UFG · estudo para a prova', size=30, color=C['muted'], w=1920,
            align='center')
rule = Rect(810, 458, 300, 5, fill=C['navy'], anim='grow')
c31 = Box(250, 500, 680, 190, title='CPC 31', title_size=42,
          s='Ativo não circulante mantido para venda e operação descontinuada', size=29)
c48 = Box(990, 500, 680, 190, title='CPC 48', title_size=42,
          s='Instrumentos financeiros: aplicações, títulos, debêntures, empréstimos', size=29)
ag = pills_centered(735, ['1 · CPC 31', '2 · CPC 48', '3 · Caso integrado', '4 · Pegadinhas', 'Mini-quiz',
                          'Recapitulação'], size=27)
sc.b('Olá! Este vídeo é para quem vai fazer a prova de Contabilidade Avançada II e está começando do zero.',
     t_main, (t_sub, 0.4), (t_cur, 0.8), (rule, 0.8))
sc.b('São duas normas: o CPC 31, do ativo mantido para venda, e o CPC 48, dos instrumentos financeiros.',
     (c31, 'w:CPC'), (c48, 'w:48'))
sc.b('Elas caem muito em prova. O plano: CPC 31, CPC 48, um caso integrado, as pegadinhas, um mini-quiz e a '
     'recapitulação.', (ag[0], 'w:31'), (ag[1], 'w:48'), (ag[2], 'w:caso'), (ag[3], 'w:pegadinhas'),
     (ag[4], 'w:mini'), (ag[5], 'w:recapitulação'))

# ============================================================ BLOCO 1
add(block_card(1, 'Ativo não circulante mantido para venda', 'CPC 31 · e operação descontinuada',
               'Bloco 1: ativo não circulante mantido para venda, o CPC 31.', 'Bloco 1 · CPC 31'))

# ---- 1.1 O que é
sc = add(Scene(S31, 'O que é ativo mantido para venda',
               desc='Definições de valor contábil e valor justo; esquema do balanço com a máquina saindo do '
                    'Imobilizado para o Circulante; analogia da OLX.'))
vc = card(100, 180, 840, title='Valor contábil (VC)', title_size=34,
          s='O que está registrado na contabilidade: **custo − depreciação acumulada**.', bar=C['navy'], size=29)
vj = card(980, 180, 840, title='Valor justo (VJ)', title_size=34,
          s='O preço que o mercado pagaria pelo bem hoje, numa venda normal.', bar=C['navy'], size=29)
olx = card(100, 180, 1720, title='Como um carro anunciado na OLX', title_size=34,
           s='Você **para de usar**, anuncia por um **preço justo** e espera **vender logo**. O dinheiro virá da '
             'venda, não do uso.', bar=C['navy'], size=29)
pl = Box(100, 400, 820, 450, title='Ativo Circulante', title_size=30, s=None, anim='fade')
pr = Box(1000, 400, 820, 450, title='Ativo Não Circulante · Imobilizado', title_size=30, s=None, anim='fade')
li = [Box(130, 470 + i * 68, 760, 56, s=t, size=27, fill=C['row_alt'], border=C['row_alt'], shadow=False, pad=12,
          valign='center', anim='fade') for i, t in enumerate(['Caixa', 'Clientes', 'Estoques'])]
ri = [Box(1030, 470 + i * 68, 760, 56, s=t, size=27, fill=C['row_alt'], border=C['row_alt'], shadow=False, pad=12,
          valign='center', anim='fade') for i, t in enumerate(['Prédio', 'Máquina', 'Veículo'])]
hm = Hi(1024, 532, 772, 68, color=C['orange'])
newl = Box(130, 680, 760, 140, s='**Ativo não circulante mantido para venda (ANCMV)**\nMáquina', size=28,
           fill=C['green_bg'], border=C['green'], shadow=False, pad=18, valign='center', anim='pop')
arr = Arrow(1020, 568, 905, 730, color=C['green'], width=6, head=24)
sc.b('Dois termos primeiro. Valor contábil é o que está registrado: o custo do bem, menos a depreciação acumulada.',
     (vc, 'w:Valor'))
sc.b('Valor justo é o preço que o mercado pagaria pelo bem hoje.', vj)
sc.b('Ativo mantido para venda é um bem do Não Circulante, como uma máquina, que a empresa decidiu vender, em vez de '
     'usar.', pl, pr, (li[0], 0.3), (li[1], 0.4), (li[2], 0.5), (ri[0], 0.6), (ri[1], 0.7), (ri[2], 0.8),
     (hm, 'w:vender'))
sc.b('Como o dinheiro virá da venda, e não do uso, ele vai para o Ativo Circulante, em linha própria.',
     (arr, 'w:vai'), (newl, 'w:Ativo'), hide=[ri[1], hm], hide_at=1.4)
sc.b('É o carro anunciado na OLX: você para de usar, anuncia por um preço justo, e espera vender logo.',
     (olx, 0.35), hide=[vc, vj])

# ---- 1.2 Critérios
sc = add(Scene(S31, 'Quando classificar? Precisa de TODOS os critérios',
               desc='Três cartões com os critérios (itens 7 e 8) e alerta laranja: intenção não basta (item 9).'))
k1 = card(100, 178, 1720, title='1 · Disponível para venda imediata', title_size=32, size=28, pad=20, bar=C['navy'],
          s='Nas condições atuais. Não pode estar esperando terminar pedidos, construir outra fábrica ou desocupar o '
            'prédio. {m}Item 7.{/}')
k2 = card(100, k1.bottom + 16, 1720, title='2 · Venda altamente provável', title_size=32, size=28, pad=20,
          bar=C['navy'],
          s='Gestão comprometida com o plano, busca ativa de comprador e preço razoável, perto do valor justo. '
            '{m}Item 8.{/}')
k3 = card(100, k2.bottom + 16, 1720, title='3 · Venda esperada em até 12 meses', title_size=32, size=28, pad=20,
          bar=C['navy'], s='Com pouca chance de desistir. {m}Item 8.{/}')
k4 = alert_box(100, k3.bottom + 16, 1720, title='Atenção', size=28, pad=20,
               s='Só a **intenção** de vender **não basta**. Já um atraso fora do controle da empresa (ex.: órgão '
                 'regulador) **não tira** a classificação. {m}Item 9.{/}')
sc.b('Para classificar, valem todos os critérios, ao mesmo tempo.')
sc.b('Um: disponível para venda imediata, nas condições atuais. Item 7.', k1)
sc.b('Dois: venda altamente provável: gestão comprometida, busca de comprador e preço razoável. Item 8.', k2)
sc.b('Três: venda esperada em até 12 meses.', k3)
sc.b('E atenção: só a intenção não basta. Já um atraso fora do controle da empresa, como um órgão regulador, não tira '
     'a classificação. Item 9.', k4)

# ---- 1.3 Classifica ou não
sc = add(Scene(S31, 'Treino: classifica ou não classifica?',
               desc='Três situações do slide 4, com pausa para pensar e resposta em verde.'))
sits = [
    ('Situação 1', 'Máquina desativada, pronta para entrega, com preço justo e corretor procurando comprador.',
     'Classifica', 'Disponível já, busca ativa, preço razoável. {m}Itens 7 e 8.{/}'),
    ('Situação 2', 'Equipamento que só será entregue depois que a nova fábrica ficar pronta.',
     'Não classifica', 'Não está disponível para venda imediata. {m}Item 7.{/}'),
    ('Situação 3', 'Bem anunciado pelo triplo do valor justo, “para testar ofertas”.',
     'Não classifica', 'O preço não é razoável em relação ao valor justo. {m}Item 8.{/}'),
]
sbox, abox = [], []
for i, (tt, s, a, why) in enumerate(sits):
    y = 180 + i * 225
    sbox.append(Box(100, y, 1140, 200, title=tt, title_size=28, title_color=C['navy2'], s=s, size=32))
    abox.append(Box(1270, y, 550, 200, title='Resposta: ' + a, title_size=32, title_color=C['green'], s=why,
                    size=27, fill=C['green_bg'], border=C['green'], anim='pop'))
sc.b('Treino rápido, com os slides: classifica ou não?')
sc.b('Máquina desativada, pronta para entrega, preço justo e corretor ativo.', sbox[0], gap=1.0)
sc.b('Classifica: cumpre tudo. Itens 7 e 8.', abox[0])
sc.b('Equipamento que só será entregue quando a nova fábrica ficar pronta.', sbox[1], gap=1.0)
sc.b('Não classifica: não está disponível para venda imediata. Item 7.', abox[1])
sc.b('Bem anunciado pelo triplo do valor justo, para testar ofertas.', sbox[2], gap=1.0)
sc.b('Não classifica: o preço não é razoável. Item 8.', abox[2])

# ---- 1.4 Regra do menor valor
sc = add(Scene(S31, 'Quanto vale? A regra do MENOR valor',
               desc='Faixa verde com a regra do item 15, o que entra em despesas de venda e a analogia da OLX.'))
f1 = Box(100, 180, 1720, None, title='CPC 31, item 15', title_size=26, title_color=C['green'], fill=C['green_bg'],
         border=C['green'], bar=C['green'], size=40,
         s='Pelo **MENOR** entre o **valor contábil** e o **valor justo menos as despesas de venda**.')
f2 = card(100, f1.bottom + GAP, 1720, title='Despesas de venda', title_size=32, bar=C['navy'], size=30,
          s='Só as **diretas e incrementais** (comissão, taxas). **Não entram** despesas administrativas gerais nem '
            'IR.')
f3 = card(100, f2.bottom + GAP, 1720, title='De volta à OLX', title_size=32, bar=C['navy'], size=30,
          s='O carro vale o **menor** entre o que está no seu controle e o que você vai **receber de fato**, já '
            'descontada a comissão.')
sc.b('A pergunta mais importante: por quanto o ativo fica registrado? Pelo menor valor, entre o valor contábil e o '
     'valor justo menos as despesas de venda. Item 15.', (f1, 'w:Pelo'))
sc.b('Despesas de venda são só as diretas, como comissão e taxas. Despesas gerais e imposto de renda não entram.', f2)
sc.b('Na OLX: o carro vale o menor entre o que está no seu controle e o que você vai receber de fato, já sem a '
     'comissão.', f3)

# ---- 1.5 Exemplo da máquina
sc = add(Scene(S31, 'Exemplo: a máquina',
               desc='Caixas com VC 150.000, VJ 140.000 e despesas 10.000; menor valor 130.000; perda 20.000; '
                    'razonetes do ativo, da redutora e da perda.'))
b_vc = NumBox(100, 180, 400, 150, 'Valor contábil', N(150000))
b_vj = NumBox(580, 180, 340, 150, 'Valor justo', N(140000))
m1 = op(930, 210, '−')
b_ds = NumBox(980, 180, 360, 150, 'Despesas de venda', N(10000))
e1 = op(1352, 210, '=')
b_lq = NumBox(1410, 180, 410, 150, 'VJ − despesas', N(130000), color=C['green'])
h_lq = Hi(1402, 172, 426, 166)
res = Box(100, 352, 1720, 80, size=31, valign='center', pad=16,
          s='Menor entre 150.000 e 130.000 = **{g}130.000{/}**   ·   perda por impairment de **{g}20.000{/}** no '
            'resultado {m}(item 20){/}')
lab = Txt(100, 455, 'Razonetes (contas em T): débito à esquerda, crédito à direita', size=26, color=C['muted'],
          weight='m')
ta = TAcc(100, 500, 520, 'Ativo não circulante mantido para venda', rows=2)
tr = TAcc(700, 500, 520, 'Redutora – perda estimada', rows=2)
tp = TAcc(1300, 500, 520, 'Perda por impairment (DRE)', rows=2)
en1 = TEnt(ta, 'D', 0, N(150000))
en2 = TEnt(tp, 'D', 0, N(20000))
en3 = TEnt(tr, 'C', 0, N(20000))
net = green_box(100, 735, 1720, size=31, pad=18, valign='center',
                s='No balanço: 150.000 − 20.000 = **{g}130.000{/}**, exatamente o menor valor.')
sc.b('Exemplo: máquina com valor contábil de 150 mil, valor justo de 140 mil, e despesas de venda de 10 mil.',
     (b_vc, 'w:valor'), (b_vj, 'w:justo'), (m1, 'w:despesas'), (b_ds, 'w:despesas'))
sc.b('Valor justo menos despesas: 130 mil. É o menor, então é esse o valor.', (e1, 0.1), (b_lq, 0.2),
     (h_lq, 'w:menor'))
sc.b('A diferença, 20 mil, é a perda por impairment: o bem vale menos do que está registrado. Vai para o resultado. '
     'Item 20.', res)
sc.b('Nos razonetes, as contas em T, débito à esquerda e crédito à direita: o ativo recebe 150 mil.',
     lab, (ta, 0.5), (tr, 0.6), (tp, 0.7), (en1, 'w:recebe'))
sc.b('A perda de 20 mil vai a débito na DRE, contra uma conta redutora. Saldo líquido: 130 mil.', (en2, 'w:perda'),
     (en3, 'w:contra'), (net, 'w:Saldo'))

# ---- 1.6 Depois da reclassificação
sc = add(Scene(S31, 'Depois da reclassificação',
               desc='Cartões: depreciação para (item 25) e ganho limitado (item 21). Barras do veículo: 80.000, '
                    '70.000 e 85.000, com teto em 80.000.'))
d1 = card(100, 178, 840, title='A depreciação para', title_size=32, bar=C['navy'], size=28,
          s='O bem deixou de ser usado: agora ele está à venda. {m}Item 25.{/}')
d2 = card(980, 178, 840, title='Ganho só até a perda já reconhecida', title_size=32, bar=C['navy'], size=28,
          s='Se o valor justo subir, o ganho tem um teto. {m}Item 21.{/}')
exl = Txt(100, 372, 'Exemplo: o veículo', size=32, weight='s', color=C['navy'])
X0, SC = 560, 1150 / 90000


def bar(y, v, label, fill, vcol=None):
    lab = Txt(100, y + 14, label, size=27, w=440, weight='m')
    r = Rect(X0, y, v * SC, 64, fill=fill, r=10, anim='grow')
    val = Txt(X0 + v * SC + 16, y + 12, N(v).fmt(), size=31, weight='b', color=vcol or C['navy'], tnum=True,
              anim='fade')
    return lab, r, val


bar1 = bar(430, 80000, 'Valor contábil original', C['navy'])
bar2 = bar(520, 70000, 'Reclassificado (perda de 10.000)', (110, 140, 176, 255))
bar3 = bar(610, 85000, 'Valor justo líquido depois', (168, 188, 212, 255))
capx = X0 + 80000 * SC
cap = Line(capx, 412, capx, 700, color=C['orange'], width=5, dash=14)
capl = Txt(capx - 120, 378, 'teto: 80.000', size=27, weight='b', color=C['orange'], anim='fade')
r6 = green_box(100, 728, 1720, size=29, pad=18,
               s='Alta de 15.000, mas o ganho reconhecido é só **{g}10.000{/}** (a perda anterior). O veículo volta '
                 'a **80.000**, nunca acima do valor contábil original.')
sc.b('Depois da reclassificação, a depreciação para: o bem não é mais usado. Item 25.', d1)
sc.b('E, se o valor justo subir, o ganho vai só até a perda já reconhecida. Item 21.', d2)
sc.b('Veículo de 80 mil, reclassificado por 70 mil: perda de 10 mil.', exl, *[(e, 0.2) for e in bar1],
     *[(e, 'w:reclassificado') for e in bar2])
sc.b('Depois, o valor justo líquido sobe para 85 mil: alta de 15 mil.', *bar3)
sc.b('Mas o ganho fica limitado a 10 mil. O veículo volta a 80 mil, nunca acima do valor original.',
     (cap, 'w:limitado'), (capl, 'w:limitado'), (r6, 'w:veículo'))

# ---- 1.7 Alerta questão 7
sc = add(Scene(S31, 'Atenção: questão 7 da lista (FGV/SUS)', alert=True,
               desc='Aviso laranja: gabarito marcado (B, 18 meses) contra a contagem de 19 meses (A).'))
q7 = card(100, 178, 1720, bar=C['orange'], size=29,
          s='Computadores comprados em **01/06/2023** por **18.000**, vida útil de 5 anos (**300 por mês**). À venda '
            'em **31/12/2024**. VJ 14.000 − despesas 1.500 = **12.500**.')
q7a = card(100, q7.bottom + GAP, 840, title='18 meses (critério do professor)', title_size=31, size=30, lh=1.55,
           s='Depreciação: **5.400**\nValor contábil: **12.600**\nMenor = **12.500** → alternativa **B** (marcada)')
q7b = card(980, q7.bottom + GAP, 840, title='19 meses (jun/2023 a dez/2024, inclusive)', title_size=31, size=30,
           lh=1.55, s='Depreciação: **5.700**\nValor contábil: **12.300**\nMenor = **12.300** → alternativa **A**')
q7c = alert_box(100, q7a.bottom + GAP, 1720, size=30,
                s='**Na prova:** siga o critério do professor (B), mas vale confirmar com ele como contar os meses.')
sc.b('Aviso rápido sobre a questão 7: computadores de 18 mil, comprados em junho de 2023, à venda em dezembro de 2024. '
     'Valor justo menos despesas: 12.500.', (q7, 'w:computadores'))
sc.b('Com 18 meses de depreciação, o menor é 12.500: alternativa B, a marcada.', q7a)
sc.b('Contando junho e dezembro, inclusive, são 19 meses, e o menor vira 12.300: alternativa A.', q7b)
sc.b('Siga o professor, mas confirme com ele como contar os meses.', q7c)

# ---- 1.8 Apresentação no BP (Exercício 3)
sc = add(Scene(S31, 'No balanço: Exercício 3 (Cia. Verão Alto)',
               desc='Valores da propriedade rural; balanço com ativo e passivo em linhas separadas; alerta contra '
                    'compensar (item 38).'))
bw4, gx = 412, 24
nb = [NumBox(100 + i * (bw4 + gx), 178, bw4, 140, lab, N(v), size=44, color=col) for i, (lab, v, col) in enumerate([
    ('Valor contábil total', 15600000, C['navy']), ('Preço − despesas de venda', 13500000, C['navy']),
    ('Perda por impairment', 2100000, C['orange']), ('Hipoteca (vai junto)', 5000000, C['navy'])])]
cols = [(650, 'left'), (210, 'right')]
bph = Row(100, 345, [(860, 'left'), (860, 'left')], ['Ativo', 'Passivo'], h=46, size=27, fill=C['head_bg'],
          color=C['navy'], weight='b', anim='fade', count=False)
bpa1 = Row(100, 391, cols, ['**Circulante:** Ativo não circulante mantido para venda', N(13500000)], h=88, size=27,
           fill=C['card'], border=C['border'])
bpa2 = Row(100, 479, cols, ['**Não circulante (RLP):** Ativo fiscal diferido', N(714000)], h=60, size=27,
           fill=C['row_alt'], border=C['border'])
bpp1 = Row(960, 391, cols, ['**Circulante:** Passivos associados a ativos mantidos para venda', N(5000000)], h=88,
           size=27, fill=C['card'], border=C['border'])
wr = alert_box(100, 570, 1720, title='Errado', size=29,
               s='Mostrar **8.500.000 líquido** (ativo menos passivo). Ativo e passivo **não se compensam**. '
                 '{m}Item 38.{/}')
nt = Txt(100, wr.bottom + 18, 'Nota explicativa: o que é o ativo, por que será vendido, prazo esperado e perda '
                              'reconhecida (item 41).', size=26, color=C['muted'], w=1720)
sc.b('No balanço, veja o Exercício 3: propriedade de 15,6 milhões, à venda por 13,5 líquidos, com perda de 2,1 '
     'milhões, e uma hipoteca de 5 milhões.', (nb[0], 'w:propriedade'), (nb[1], 'w:venda'), (nb[2], 'w:perda'),
     (nb[3], 'w:hipoteca'))
sc.b('O ativo vai para o Circulante, por 13,5 milhões. A hipoteca, para o Passivo Circulante.', bph, (bpa1, 0.3),
     (bpp1, 'w:hipoteca'))
sc.b('O ativo fiscal diferido fica no Não Circulante. Já explico o que é.', bpa2)
sc.b('E atenção: não se compensa ativo com passivo. Mostrar 8,5 milhões líquidos está errado. Item 38.', wr,
     (nt, 'end'))

# ---- 1.9 Desistência (Exercício 2)
sc = add(Scene(S31, 'Desistiu da venda? Exercício 2 (Cia. Fala Alto)',
               desc='Edifício volta ao Imobilizado pelo menor entre 1.280.000 e 1.250.000 (item 27); ajuste no '
                    'resultado das operações continuadas (item 28).'))
x2 = card(100, 178, 1720, bar=C['navy'], size=28, title='O edifício em 31/12/X5', title_size=30,
          s='Custo 4.000.000 − depreciação de 64% (2.560.000) = **VC 1.440.000**. VJ − despesas = 1.120.000 → perda '
            'de **320.000**. Depreciação anual: **160.000**.')
x2r = obs_box(100, x2.bottom + GAP, 1720, size=29,
              s='Desistiu? Volta pelo **MENOR** entre (a) o valor contábil que teria **se nunca tivesse saído** e '
                '(b) o **valor recuperável** na data. {m}Item 27.{/}')
yb = x2r.bottom + GAP
x2a = NumBox(100, yb, 820, 170, '(a) Se nunca tivesse saído: 1.440.000 − 160.000', N(1280000), size=52)
x2b = NumBox(1000, yb, 820, 170, '(b) Valor recuperável na data da desistência', N(1250000), size=52,
             color=C['green'])
x2h = Hi(992, yb - 8, 836, 186)
x2c = green_box(100, yb + 200, 1720, size=29, pad=18,
                s='Volta ao Imobilizado por **{g}1.250.000{/}**. O ajuste vai para o **resultado das operações '
                  'continuadas** (item 28), **nunca direto no PL**.')
sc.b('E se a empresa desistir? No Exercício 2, um edifício volta ao Imobilizado pelo menor entre dois valores. '
     'Item 27.', (x2, 'w:Exercício'), (x2r, 'w:menor'))
sc.b('O valor que teria se nunca tivesse saído: 1.440.000, menos um ano de depreciação: 1.280.000.', x2a)
sc.b('E o valor recuperável: 1.250.000, que é o menor.', x2b, (x2h, 'w:menor'))
sc.b('O ajuste vai para o resultado das operações continuadas, item 28, nunca direto no PL.', x2c)

# ---- 1.10 Operação descontinuada
sc = add(Scene(S31, 'Operação descontinuada',
               desc='Definição (item 32), regra da linha única após o IR (item 33a) e esquema da DRE.'))
od1 = card(100, 178, 1720, bar=C['navy'], size=30,
           s='Parte relevante da empresa (**linha de negócios**, **área geográfica** ou **controlada comprada só '
             'para revender**) que foi vendida ou está à venda. {m}Item 32.{/}')
od2 = green_box(100, od1.bottom + GAP, 1720, size=30, pad=20,
                s='Na DRE: **linha única, já depois do IR**, separada das operações continuadas. '
                  '{m}Item 33, letra a.{/}')
dre_lines = ['Receitas', '(−) Custos e despesas', '(=) Resultado antes do IR', '(−) IR',
             '**(=) Resultado das operações continuadas**',
             '**{g}(+/−) Resultado líquido das operações descontinuadas{/}**', '**(=) Lucro líquido**']
yd = od2.bottom + 30
drows = [Row(360, yd + i * 44, [(1200, 'left')], [t], h=44, size=27,
             fill=C['card'] if i % 2 == 0 else C['row_alt'], border=C['border']) for i, t in enumerate(dre_lines)]
dhi = Hi(352, yd + 5 * 44 - 4, 1216, 52)
dnote = Txt(360, yd + 7 * 44 + 14, 'Despesas gerais que não são da unidade vendida ficam nas continuadas.', size=26,
            color=C['muted'], w=1200, align='center')
sc.b('Operação descontinuada é uma parte relevante da empresa, como uma linha de negócios ou área geográfica, vendida '
     'ou à venda. Item 32.', od1)
sc.b('Na DRE, ela vem numa linha única, depois do imposto de renda, separada das continuadas. Item 33, letra a.', od2,
     *[(r, 0.8 + 0.15 * i) for i, r in enumerate(drows)], (dhi, 'w:separada'), (dnote, 'end'))

# ---- 1.11 Questão 8 (DRE) + alerta
sc = add(Scene(S31, 'Questão 8 da lista: a DRE na prática', alert=False,
               desc='DRE da questão 8 montada linha a linha; cálculo da Fábrica 2; aviso laranja sobre o gabarito '
                    'B (200) versus a conta (140, alternativa E).'))
cq = [(640, 'left'), (240, 'right')]
q8h = Row(100, 176, cq, ['DRE · Questão 8 (UFPR/FPMA)', 'Valor'], h=46, size=26, fill=C['head_bg'], color=C['navy'],
          weight='b', anim='fade', count=False)
q8 = [('Receitas (Fábrica 1)', N(1500), False), ('(−) Custos', N(800, paren=True), False),
      ('(−) Despesas adm. gerais', N(400, paren=True), False),
      ('**(=) Resultado antes do IR**', N(300, bold=True), False), ('(−) IR 30%', N(90, paren=True), False),
      ('**(=) Resultado das operações continuadas**', N(210, bold=True), False),
      ('**{g}Resultado líquido das descontinuadas{/}**', N(140, bold=True, color=C['green']), True),
      ('**(=) Lucro líquido**', N(350, bold=True), False)]
q8r = [Row(100, 222 + i * 46, cq, [a, b], h=46, size=26, fill=C['card'] if i % 2 == 0 else C['row_alt'],
           border=C['border']) for i, (a, b, _) in enumerate(q8)]
f2c = card(1020, 176, 800, title='Fábrica 2 (vendida)', title_size=30, size=28, lh=1.5,
           s='Receita 500 − custos 300 = **200** antes do IR\nIR 30% = 60\nLíquido = **{g}140{/}** → linha única')
q8a = alert_box(100, 618, 1720, title='Atenção: o gabarito marcado diverge da conta', size=26, pad=20,
                s='O professor marcou **B** (“descontinuadas = 200”). Mas 200 é o valor **antes** do IR; o item 33a '
                  'pede valor único **após** os tributos (**140**). Pela conta, fecha a **E** (IR das continuadas = '
                  '90). Confirme com o professor qual leitura ele espera.')
sc.b('Na questão 8, a Fábrica 1 continua: receita de 1.500, custos de 800, despesas gerais de 400.', q8h,
     (q8r[0], 'w:receita'), (q8r[1], 'w:custos'), (q8r[2], 'w:despesas'))
sc.b('Continuadas: 300 antes do IR, 210 depois.', (q8r[3], 'w:300'), (q8r[4], 'w:210'), (q8r[5], 'w:210'))
sc.b('A Fábrica 2, vendida, dá 140 depois do IR: só essa linha vai à DRE. Lucro líquido: 350.', f2c,
     (q8r[6], 'w:só'), (q8r[7], 'w:Lucro'))
sc.b('Aviso: o professor marcou a B, 200. Mas 200 é antes do IR; o item 33 pede depois dos tributos. Pela conta, '
     'fecha a E. Confirme com ele.', q8a)

# ---- 1.12 Lado fiscal
sc = add(Scene(S31, 'O lado fiscal (Brasil)',
               desc='Definições de LALUR e ativo fiscal diferido; fluxo da perda: indedutível (Lei 12.973/2014, '
                    'art. 32) → adição → ativo fiscal diferido; na venda, exclusão e baixa; exemplo 20.000 × 34%.'))
lz = card(100, 176, 840, title='LALUR', title_size=32, bar=C['navy'], size=27,
          s='Livro de Apuração do Lucro Real. Parte do lucro contábil e faz ajustes até o lucro tributável: '
            '**adição** aumenta, **exclusão** diminui.')
af = card(980, 176, 840, title='Ativo fiscal diferido', title_size=32, bar=C['navy'], size=27,
          s='Imposto que a empresa vai **recuperar no futuro**, quando a despesa passar a ser dedutível.')
yf = max(lz.bottom, af.bottom) + 34
fw, fg = 380, 66
fl = [Box(100 + i * (fw + fg), yf, fw, 140, s=s, size=27, align='center', valign='center', pad=16,
          fill=fill, border=bd)
      for i, (s, fill, bd) in enumerate([
          ('**Perda por impairment** na contabilidade', None, None),
          ('**Indedutível** agora\n{m}Lei 12.973/2014, art. 32{/}', None, None),
          ('LALUR:\n**adição**', C['orange_bg'], C['orange']),
          ('Nasce o **ativo fiscal diferido**', C['green_bg'], C['green'])])]
fa = [Arrow(100 + i * (fw + fg) + fw + 6, yf + 70, 100 + (i + 1) * (fw + fg) - 6, yf + 70, width=5, head=18)
      for i in range(3)]
yv = yf + 175
vl = Txt(100, yv + 30, 'Na venda:', size=32, weight='b', color=C['navy'])
g1 = Box(546, yv, fw, 100, s='LALUR: **exclusão**', size=28, align='center', valign='center', pad=14,
         fill=C['orange_bg'], border=C['orange'])
ga = Arrow(546 + fw + 6, yv + 50, 992 - 6, yv + 50, width=5, head=18)
g2 = Box(992, yv, fw + 446, 100, s='Ativo fiscal diferido **baixado**', size=28, align='center', valign='center',
         pad=14)
calc = green_box(100, yv + 128, 1720, size=31, pad=18, valign='center',
                 s='Máquina: perda de 20.000 × 34% = ativo fiscal diferido de **{g}6.800{/}**')
sc.b('No lado fiscal, o LALUR é o livro do lucro real: parte do lucro contábil e faz adições e exclusões.',
     (lz, 'w:LALUR'))
sc.b('Ativo fiscal diferido é o imposto que a empresa vai recuperar no futuro.', af)
sc.b('A perda por impairment é indedutível quando registrada: Lei 12.973, artigo 32. Vira adição no LALUR, e gera '
     'ativo fiscal diferido.', fl[0], (fa[0], 'w:indedutível'), (fl[1], 'w:indedutível'), (fa[1], 'w:Vira'),
     (fl[2], 'w:Vira'), (fa[2], 'w:gera'), (fl[3], 'w:gera'))
sc.b('Na venda, vira exclusão, e o diferido é baixado. Na máquina: 20 mil vezes 34%, 6.800.', vl, (g1, 'w:exclusão'),
     (ga, 'w:diferido'), (g2, 'w:diferido'), (calc, 'w:máquina'))

# ---- 1.13 Exercício 1 — passo 1
sc = add(Scene(S31, 'Exercício 1 · Cia Boa Viagem: o valor contábil',
               desc='Dados do exercício e tabela do passo 1 (veículo + reforma = 1.933.333).'))
ei = card(100, 176, 1720, bar=C['navy'], size=30, pad=20,
          s='Veículo colocado à venda em **31/12/X5**. Venda em **31/01/X6** por **800.000**. IR de **34%**.')
p1 = Txt(100, ei.bottom + 28, 'Passo 1 · Valor contábil na data da decisão', size=32, weight='b', color=C['navy'])
cols1 = [(800, 'left'), (300, 'right'), (300, 'right'), (320, 'right')]
t1h, t1r = table(100, ei.bottom + 82, cols1, ['Item', 'Custo', 'Depreciação', 'Valor contábil'], [
    ['Veículo (60% depreciado)', N(4000000), N(2400000, paren=True), N(1600000)],
    ['Reforma do estofamento (1/3 depreciado)', N(500000), N(166667, paren=True), N(333333)],
    ['**Total**', N(4500000, bold=True), N(2566667, paren=True, bold=True), N(1933333, bold=True, color=C['green'])],
], rh=62, size=29)
sc.b('Agora, o Exercício 1, da Cia. Boa Viagem, com todos os lançamentos: um veículo à venda, vendido depois por 800 '
     'mil. IR de 34%.', (ei, 'w:veículo'))
sc.b('Passo 1, o valor contábil. Veículo: 4 milhões, 60% depreciado; sobra 1.600.000.', p1, (t1h, 0.3),
     (t1r[0], 'w:Veículo'))
sc.b('Com a reforma, o total é 1.933.333.', t1r[1], (t1r[2], 'w:total'))

# ---- 1.14 Exercício 1 — passo 2
sc = add(Scene(S31, 'Exercício 1 · Passo 2: a regra do menor valor',
               desc='VJ 1.000.000 − despesas 300.000 = 700.000; comparação com 1.933.333; perda 1.233.333.'))
p2a = NumBox(100, 180, 470, 150, 'Valor justo', N(1000000))
p2m = op(590, 210, '−')
p2b = NumBox(650, 180, 470, 150, 'Despesas de venda', N(300000))
p2e = op(1140, 210, '=')
p2c = NumBox(1200, 180, 620, 150, 'VJ − despesas', N(700000), color=C['green'])
p2d = NumBox(100, 390, 780, 150, 'Valor contábil (passo 1)', N(1933333))
p2v = Txt(880, 438, 'contra', size=36, weight='s', color=C['muted'], w=160, align='center', anim='fade')
p2f = NumBox(1040, 390, 780, 150, 'VJ − despesas', N(700000), color=C['green'], note='o menor')
p2h = Hi(1032, 382, 796, 166)
p2r = Box(100, 590, 1720, None, title='Perda por impairment', title_color=C['green'], title_size=32,
          s='1.933.333 − 700.000 = **{g}1.233.333{/}**', size=44, fill=C['green_bg'], border=C['green'],
          bar=C['green'])
sc.b('Passo 2: valor justo de 1 milhão, menos 300 mil de despesas: 700 mil.', (p2a, 'w:valor'), (p2m, 'w:menos'),
     (p2b, 'w:menos'), (p2e, 'w:700'), (p2c, 'w:700'))
sc.b('O menor é 700 mil. Perda por impairment de 1.233.333.', p2d, (p2v, 0.3), (p2f, 0.5), (p2h, 'w:menor'),
     (p2r, 'w:Perda'))

# ---- 1.15 Exercício 1 — lançamentos 1 a 4
sc = add(Scene(S31, '31/12/X5: tirando o veículo do Imobilizado',
               desc='Lançamentos 1 a 4 montados linha a linha; razonetes de Veículos (zera) e do ativo mantido '
                    'para venda (1.933.333).'))
jw = (70, 660, 180, 180)
jh, jr = journal(100, 178, [
    ('1', 'D', 'Depreciação acumulada – veículo', 2400000), ('', 'C', 'Veículos (Imobilizado)', 2400000),
    ('2', 'D', 'Depreciação acumulada – reforma', 166667), ('', 'C', 'Reforma do veículo (Imobilizado)', 166667),
    ('3', 'D', 'Ativo não circulante mantido para venda', 1600000), ('', 'C', 'Veículos (Imobilizado)', 1600000),
    ('4', 'D', 'Ativo não circulante mantido para venda', 333333), ('', 'C', 'Reforma do veículo (Imobilizado)', 333333),
], widths=jw, rh=50)
tv = TAcc(1260, 178, 560, 'Veículos (Imobilizado)', rows=3, rh=50)
tv0 = TEnt(tv, 'D', 0, N(4000000), 'custo')
tv1 = TEnt(tv, 'C', 0, N(2400000), '(1)')
tv3 = TEnt(tv, 'C', 1, N(1600000), '(3)')
tvs = TSaldo(tv, 2, '0', side='D', color=C['navy'])
tn = TAcc(1260, 470, 560, 'Ativo não circulante mantido para venda', rows=3, rh=50)
tn3 = TEnt(tn, 'D', 0, N(1600000), '(3)')
tn4 = TEnt(tn, 'D', 1, N(333333), '(4)')
tns = TSaldo(tn, 2, N(1933333), side='D')
jn = Txt(100, 640, 'Lançamentos 1 e 2: zeram a depreciação acumulada contra o próprio bem.\nLançamentos 3 e 4: '
                   'transferem o valor contábil para o ativo mantido para venda.', size=25, color=C['muted'], w=1090,
         lh=1.45)
sc.b('Lançamentos de 31 de dezembro de X5. Primeiro, tiramos o veículo do Imobilizado.', jh, tv, (tv0, 0.6))
sc.b('Um: debita a depreciação acumulada do veículo, e credita Veículos.', (jr[0], 'w:debita'),
     (jr[1], 'w:credita'), (tv1, 'w:credita'))
sc.b('Dois: o mesmo para a reforma.', (jr[2], 0.1), (jr[3], 'f:0.5'))
sc.b('Três: debita o ativo mantido para venda, e credita Veículos, pelo valor contábil.', (jr[4], 'w:debita'),
     (tn, 'w:debita'), (jr[5], 'w:credita'), (tn3, 'w:credita'), (tv3, 'w:credita'))
sc.b('Quatro: o mesmo para a reforma.', (jr[6], 0.1), (jr[7], 'f:0.5'), (tn4, 'f:0.5'))
sc.b('Veículos zera, e o ativo mantido para venda fica com 1.933.333.', (tvs, 'w:zera'), (tns, 'w:fica'), (jn, 'end'))

# ---- 1.16 Exercício 1 — perda e IR
sc = add(Scene(S31, '31/12/X5: a perda e o imposto diferido',
               desc='Lançamentos 5, 6 e IR diferido; razonete do ativo mantido para venda com saldo de 700.000; '
                    'observação em azul sobre os lançamentos de IR.'))
kh, kr = journal(100, 178, [
    ('5', 'D', 'Perda por impairment (DRE)', 1233333), ('', 'C', 'Redutora – perda estimada ANCMV', 1233333),
    ('6', 'D', 'Redutora – perda estimada ANCMV', 1233333), ('', 'C', 'Ativo não circulante mantido para venda', 1233333),
    ('IR', 'D', 'Ativo fiscal diferido (34% × 1.233.333)', 419333), ('', 'C', 'IR/CSLL diferido (DRE)', 419333),
], widths=jw, rh=50)
tk = TAcc(1260, 178, 560, 'Ativo não circulante mantido para venda', rows=2, rh=50)
tk0 = TEnt(tk, 'D', 0, N(1933333), 'saldo')
tk6 = TEnt(tk, 'C', 0, N(1233333), '(6)')
tks = TSaldo(tk, 1, N(700000), side='D')
kob = obs_box(100, 560, 1090, size=25, title='Observação', title_size=27,
              s='Os lançamentos de IR não aparecem na correção manuscrita do Exercício 1, mas o enunciado pede '
                '“considerando um IR de 34%”. Eles seguem o mesmo padrão que o professor usou nos Exercícios 2 e 3.')
sc.b('Agora, a perda. Cinco: debita Perda por impairment, na DRE, e credita a redutora.', kh, tk,
     (tk0, 0.5), (kr[0], 'w:debita'), (kr[1], 'w:credita'))
sc.b('Seis: baixa a redutora contra o ativo. Saldo do razonete: 700 mil, o menor valor.', (kr[2], 'w:baixa'),
     (kr[3], 'w:contra'), (tk6, 'w:contra'), (tks, 'w:Saldo'))
sc.b('E o imposto: 34% da perda vira ativo fiscal diferido, contra IR diferido na DRE.', (kr[4], 'w:vira'),
     (kr[5], 'w:contra'))
sc.b('Observação: os lançamentos de IR não estão na correção manuscrita, mas seguem o padrão dos Exercícios 2 e 3.',
     kob)

# ---- 1.17 Exercício 1 — venda
sc = add(Scene(S31, '31/01/X6: a venda por 800.000',
               desc='Lançamentos 7, 8 e baixa do IR diferido; razonete zera; ganho contábil de 100.000.'))
vh, vr = journal(100, 178, [
    ('7', 'D', 'Caixa', 800000), ('', 'C', 'Receita de venda de ANCMV (DRE)', 800000),
    ('8', 'D', 'Custo do ANCMV vendido (DRE)', 700000), ('', 'C', 'Ativo não circulante mantido para venda', 700000),
    ('IR', 'D', 'IR/CSLL diferido (DRE)', 419333), ('', 'C', 'Ativo fiscal diferido', 419333),
], widths=jw, rh=50)
tw = TAcc(1260, 178, 560, 'Ativo não circulante mantido para venda', rows=2, rh=50)
tw0 = TEnt(tw, 'D', 0, N(700000), 'saldo')
tw8 = TEnt(tw, 'C', 0, N(700000), '(8)')
tws = TSaldo(tw, 1, '0', side='D', color=C['navy'])
vg = green_box(100, 560, 1090, size=30, pad=20,
               s='Resultado da venda: 800.000 − 700.000 = **{g}ganho contábil de 100.000{/}**')
sc.b('Em janeiro de X6, a venda por 800 mil. Sete: debita Caixa e credita Receita de venda.', vh, tw,
     (tw0, 0.5), (vr[0], 'w:debita'), (vr[1], 'w:credita'))
sc.b('Oito: debita Custo do ativo vendido e credita o ativo mantido para venda, 700 mil. O razonete zera.',
     (vr[2], 'w:debita'), (vr[3], 'w:credita'), (tw8, 'w:credita'), (tws, 'w:zera'))
sc.b('Ganho contábil de 100 mil. E o ativo fiscal diferido é baixado, porque a perda vira exclusão no LALUR.', vg,
     (vr[4], 'w:ativo'), (vr[5], 'w:baixado'))

# ============================================================ BLOCO 2
add(block_card(2, 'Instrumentos financeiros', 'CPC 48 · com CPC 39 e CPC 08',
               'Bloco 2: instrumentos financeiros, o CPC 48.', 'Bloco 2 · CPC 48'))

# ---- 2.1 O que é
sc = add(Scene(S48, 'O que é instrumento financeiro',
               desc='Definição; esquema contrato entre duas empresas; o que é e o que não é; exemplo do seguro '
                    'pago antecipadamente (CPC 39, AG11).'))
i1 = card(100, 176, 1720, bar=C['navy'], size=32,
          s='Qualquer contrato que gera um **ativo financeiro** para uma empresa e um **passivo financeiro** (ou '
            'instrumento de patrimônio) para outra.')
yi = i1.bottom + 30
ea = Box(240, yi, 560, 130, title='Empresa A', title_size=30, s='tem o **direito** de receber dinheiro',
         size=27, align='center', valign='center', pad=18)
eb = Box(1120, yi, 560, 130, title='Empresa B', title_size=30, s='tem a **obrigação** de pagar', size=27,
         align='center', valign='center', pad=18)
eaa = Arrow(1110, yi + 65, 812, yi + 65, color=C['navy'], width=5, head=20)
eal = Txt(810, yi + 20, 'contrato', size=26, weight='s', color=C['muted'], w=300, align='center', anim='fade')
yy = yi + 160
iy = card(100, yy, 840, title='É instrumento financeiro', title_color=C['green'], title_size=31, border=C['green'],
          size=28, s='Aplicações · títulos · ações · debêntures · empréstimos · contas a receber')
inn = card(980, yy, 840, title='Não é', title_color=C['orange'], title_size=31, border=C['orange'], size=28,
           s='**Despesas antecipadas** e **estoques**: dão direito a bens ou serviços, **não a dinheiro**.')
iseg = obs_box(100, max(iy.bottom, inn.bottom) + GAP, 1720, size=27,
               s='Clássico de prova: **seguro pago antecipadamente** dá direito a um serviço (a cobertura), então '
                 '**não é** ativo financeiro. {m}CPC 39, item AG11.{/}')
sc.b('Instrumento financeiro é um contrato que gera um ativo financeiro para uma empresa, e um passivo financeiro, ou '
     'um instrumento de patrimônio, para outra.', i1)
sc.b('Um lado tem o direito de receber dinheiro; o outro, a obrigação de pagar. Exemplos: aplicações, títulos, ações, '
     'debêntures e empréstimos.', (ea, 'w:direito'), (eaa, 'w:outro'), (eal, 'w:outro'), (eb, 'w:obrigação'),
     (iy, 'w:Exemplos'))
sc.b('Não são: despesas antecipadas e estoques, que dão direito a bens ou serviços, como o seguro pago antes. CPC 39, '
     'item AG11.', inn, (iseg, 'w:como'))

# ---- 2.2 Duas perguntas, três categorias
sc = add(Scene(S48, 'Classificação: duas perguntas, três categorias',
               desc='Quadro animado: modelo de negócios → fluxos de principal e juros → custo amortizado, VJORA ou '
                    'VJR, com o destino de cada variação.'))
q1 = Box(460, 170, 1000, None, s='**Pergunta 1:** qual é o **modelo de negócios**?', size=32, fill=C['navy'],
         border=C['navy'], color=C['white'], align='center', pad=18)
XC = [100, 690, 1280]
CW = 540
br_ = [Box(XC[i], 296, CW, 64, s=s, size=27, align='center', valign='center', pad=10, anim='pop')
       for i, s in enumerate(['Só **receber** os fluxos', 'Receber **e vender**', 'Negociar / outro (ações, derivativos)'])]
qb = [Box(XC[i], 384, CW, 56, s='Pergunta 2: só principal e juros? **Sim**', size=24, align='center', valign='center',
          pad=8, fill=C['blue_bg'], border=C['navy2'], shadow=False, anim='fade') for i in range(2)]
q1b = q1.bottom
brA = [Arrow(960, q1b + 4, XC[i] + CW / 2, 290, width=4, head=16, color=C['navy2']) for i in range(3)]
cat = [Box(XC[i], 462, CW, 132, title=t, title_size=36, title_color=C['white'], s=s, size=22,
           color=(200, 216, 238, 255), fill=C['navy'], border=C['navy'], align='center', pad=16, anim='pop')
       for i, (t, s) in enumerate([('Custo amortizado', 'valor inicial + juros − recebimentos − perdas esperadas'),
                                   ('VJORA', 'valor justo por meio de outros resultados abrangentes'),
                                   ('VJR', 'valor justo por meio do resultado')])]
desc = [Box(XC[i], 618, CW, None, s=s, size=26, align='center', pad=18, border=bd)
        for i, (s, bd) in enumerate([
            ('Só os **juros** (taxa efetiva) vão para o resultado.', None),
            ('Juros no resultado. Variação do VJ no **PL** (Ajustes de Avaliação Patrimonial). Na venda, o AAP vai '
             'para o resultado.', None),
            ('**Tudo** no resultado. Custos de transação viram **despesa**.', None)])]
sc.b('Para classificar um ativo financeiro, o CPC 48 faz duas perguntas. Primeira: qual é o modelo de negócios? '
     'Segunda: os fluxos são só principal e juros?', (q1, 'w:Primeira'), (qb[0], 'w:Segunda'), (qb[1], 'w:Segunda'))
sc.b('Só receber os fluxos: custo amortizado. Só os juros vão para o resultado.', brA[0], (br_[0], 0.1),
     (cat[0], 'w:custo'), (desc[0], 'w:juros'))
sc.b('Receber e vender: VJORA. Juros no resultado, e a variação do valor justo no PL, em Ajustes de Avaliação '
     'Patrimonial.', brA[1], (br_[1], 0.1), (cat[1], 'f:0.2'), (desc[1], 'w:Juros'))
sc.b('Qualquer outro caso, como ações e derivativos: VJR. Tudo vai para o resultado.', brA[2], (br_[2], 0.1),
     (cat[2], 'f:0.5'), (desc[2], 'w:Tudo'))

# ---- 2.3 Termos
sc = add(Scene(S48, 'Três termos: mensuração inicial, custo amortizado e taxa efetiva',
               desc='Cartões com os três termos e nota sobre o modelo de negócios e os nomes antigos do CPC 38.'))
m1c = card(100, 176, 1720, title='Mensuração inicial', title_size=32, bar=C['navy'], size=29, pad=22,
           s='Valor justo **+ custos de transação**. Exceção: no **VJR**, os custos vão direto para a **despesa**.')
m2c = card(100, m1c.bottom + 18, 1720, title='Custo amortizado', title_size=32, bar=C['navy'], size=29, pad=22,
           s='Valor inicial **+ juros pela taxa efetiva − recebimentos − perdas de crédito esperadas**. '
             '{m}(Perdas esperadas valem para custo amortizado e VJORA.){/}')
m3c = card(100, m2c.bottom + 18, 1720, title='Taxa efetiva', title_size=32, bar=C['navy'], size=29, pad=22,
           s='A taxa que reflete o **custo real** da operação, já considerando os custos de transação. Juros '
             '**efetivos**, não nominais.')
m4c = obs_box(100, m3c.bottom + 18, 1720, size=26, pad=20,
              s='A classificação vem do **modelo de negócios**, não da “intenção” isolada. Nome antigo (CPC 38): '
                '“disponível para venda” é o que hoje é o **VJORA**.')
sc.b('Três termos. Mensuração inicial: valor justo, mais custos de transação; no VJR, eles vão para a despesa.',
     (m1c, 'w:Mensuração'))
sc.b('Custo amortizado: valor inicial, mais juros pela taxa efetiva, menos recebimentos e perdas esperadas.', m2c)
sc.b('Taxa efetiva: o custo real da operação, com os custos de transação.', m3c)
sc.b('E o nome antigo, disponível para venda, hoje é o VJORA.', m4c)

# ---- 2.4 Exemplo 50.000 a 2%
sc = add(Scene(S48, 'Exemplo: título de 50.000 a 2% ao mês',
               desc='O mesmo título nas três categorias, mês 1 e mês 2 (exemplo dos slides).'))
dm1 = Box(100, 172, 1720, 62, s='**Mês 1:** juros = 2% × 50.000 = **1.000**   ·   valor justo no fim = **52.000**',
          size=30, pad=12, valign='center')
dm2 = Box(100, 246, 1720, 62, s='**Mês 2:** juros = 2% × 51.000 = **1.020**   ·   valor justo no fim = **52.500**',
          size=30, pad=12, valign='center')
X3 = [100, 683, 1266]
W3 = 553
hd = [Box(X3[i], 330, W3, 66, s=f'**{t}**', size=31, fill=C['navy'], border=C['navy'], color=C['white'],
          align='center', valign='center', pad=10, anim='fade') for i, t in enumerate(['Custo amortizado', 'VJORA',
                                                                                         'VJR'])]
m1s = ['**Mês 1:** receita de 1.000\nSaldo: **51.000**\n{m}valor justo ignorado{/}',
       '**Mês 1:** 1.000 de juros no resultado\n+ 1.000 no **AAP (PL)**\nSaldo: **52.000**',
       '**Mês 1:** juros de 1.000\n+ ganho de VJ de 1.000, tudo no resultado\nSaldo: **52.000**']
m2s = ['**Mês 2:** receita de 1.020\nSaldo: **52.020**', None,
       '**Mês 2:** juros de 1.020 (sobre o CA de 51.000)\n− perda de VJ de 520\nSaldo: **52.500**']
c1s = [Box(X3[i], 410, W3, 170, s=s, size=26, lh=1.45, pad=18) for i, s in enumerate(m1s)]
c2s = [Box(X3[i], 596, W3, 170, s=s, size=26, lh=1.45, pad=18) if s else None for i, s in enumerate(m2s)]
sc.b('Título de 50 mil, a 2% ao mês. No mês 1: juros de mil, e valor justo de 52 mil.', *hd,
     (dm1, 'w:mês'))
sc.b('Custo amortizado: só os juros. Saldo de 51 mil.', c1s[0])
sc.b('VJORA: juros no resultado, e mil no PL. Saldo de 52 mil.', c1s[1])
sc.b('VJR: juros e ganho de valor justo, tudo no resultado.', c1s[2])
sc.b('No mês 2, os juros são sobre o custo amortizado: 1.020. Valor justo de 52.500.', dm2)
sc.b('O custo amortizado vai a 52.020. No VJR, juros de 1.020 e perda de 520.', c2s[0], (c2s[2], 'f:0.45'))

# ---- 2.5 Alerta questão 16
sc = add(Scene(S48, 'Atenção: questão 16 da lista (FGV/CVM 2024)', alert=True,
               desc='Aviso laranja: professor marcou B (perda de 580 na DRE do ano 2); pela conta acumulada fecha a '
                    'C (saldo credor de 580; perda de 2.780 na DRE).'))
q16 = card(100, 176, 1720, bar=C['orange'], size=30, pad=18, s='Título (TVM) de **98.000** a **10% ao ano**, '
                                                               'classificado no **VJR**.')
c16 = [(120, 'center'), (300, 'right'), (300, 'right'), (480, 'right'), (520, 'right')]
qh, qr = table(100, q16.bottom + 20, c16, ['Ano', 'CA no fim', 'VJ no fim', 'Saldo da marcação no BP',
                                           'Marcação na DRE do ano'], [
    ['1', N(107800), N(110000), '+2.200 (devedor)', 'ganho 2.200'],
    ['2', N(118580), N(118000), '**−580 (credor)**', '**perda 2.780**'],
    ['3', N(130438), N(132000), '+1.562 (devedor)', 'ganho 2.142'],
], rh=52, size=27)
yq = q16.bottom + 20 + 52 * 4 + 22
qa = card(100, yq, 840, title='Professor: alternativa B', title_size=30, size=27,
          s='Perda de **580** na DRE do ano 2. Só fica certa se cada ano for comparado **isoladamente**.')
qb2 = card(980, yq, 840, title='Pela conta acumulada: alternativa C', title_size=30, title_color=C['green'],
           border=C['green'], size=27,
           s='Saldo **credor de 580** no BP. Na DRE do ano 2, a perda é de **2.780** (o ano 1 já tinha ganho de '
             '2.200).')
qc = alert_box(100, max(qa.bottom, qb2.bottom) + 20, 1720, size=29, pad=18,
               s='**Na prova:** confirme com o professor o raciocínio dele.')
sc.b('Outro aviso rápido: questão 16 do CPC 48. Título de 98 mil, a 10% ao ano, no VJR.', q16, (qh, 'w:Título'))
sc.b('No ano 2, o saldo da marcação é 580 credor, mas a perda do ano na DRE é 2.780, porque o ano 1 teve ganho.',
     qr[0], (qr[1], 0.4), (qr[2], 'end'))
sc.b('O professor marcou a B, perda de 580. Pela conta acumulada, fecha a C. Confirme com ele o raciocínio.', qa,
     (qb2, 'w:Pela'), (qc, 'w:Confirme'))

# ---- 2.6 Passivos: debêntures e taxa efetiva
sc = add(Scene(S48, 'Passivos financeiros: debêntures e taxa efetiva',
               desc='Captação de 20.000.000 com custos de 208.000; lançamento; despesa do ano 1 de 1.979.200 '
                    '(questão 17).'))
pd = card(100, 176, 1720, bar=C['navy'], size=29,
          s='**Debênture:** título de dívida que a empresa emite para captar dinheiro. Para passivos, a regra é o '
            '**custo amortizado**; os custos de captação **reduzem o valor recebido** (CPC 08).')
yp = pd.bottom + 26
pa = NumBox(100, yp, 520, 140, 'Captação', N(20000000), size=46)
pm = op(632, yp + 30, '−')
pb = NumBox(690, yp, 440, 140, 'Custos de transação', N(208000), size=46)
pe = op(1144, yp + 30, '=')
pc = NumBox(1200, yp, 620, 140, 'Valor líquido recebido', N(19792000), size=46, color=C['green'])
ph, pr_ = journal(100, yp + 166, [
    ('', 'D', 'Caixa', 19792000), ('', 'D', 'Custos de transação a apropriar (redutora do passivo)', 208000),
    ('', 'C', 'Debêntures a pagar', 20000000)], widths=(40, 1060, 310, 310), rh=46)
pg = green_box(100, yp + 166 + 46 * 4 + 20, 1720, size=30, pad=18,
               s='Taxa efetiva de 10% → despesa financeira do ano 1 = 19.792.000 × 10% = **{g}1.979.200{/}**')
sc.b('Passivos financeiros, como debêntures, que são títulos de dívida, ficam no custo amortizado; e os custos de '
     'captação reduzem o valor recebido.', pd)
sc.b('Na questão 17, a empresa capta 20 milhões, com 208 mil de custos, e recebe o líquido.', (pa, 'w:capta'),
     (pm, 'w:208'), (pb, 'w:208'), (pe, 'w:recebe'), (pc, 'w:recebe'))
sc.b('Lançamento: debita Caixa e Custos a apropriar, redutora do passivo, e credita Debêntures a pagar.', ph,
     (pr_[0], 'w:debita'), (pr_[1], 'w:Custos'), (pr_[2], 'w:credita'))
sc.b('Com taxa efetiva de 10% sobre o líquido, a despesa do ano 1 é 1.979.200. Taxa efetiva, nunca a nominal.', pg)

# ---- 2.7 Debênture conversível — conceito
sc = add(Scene(S48, 'Debênture conversível: separar passivo e PL',
               desc='Barra dividindo 100.000 em passivo 85.000 e PL 15.000; custos de 13.000 rateados 85% / 15% '
                    '(Cia. Topa Tudo).'))
dc1 = card(100, 176, 1720, bar=C['navy'], size=29,
           s='O investidor pode trocar a debênture por **ações**. É um **instrumento composto** (CPC 39): uma parte '
             'é **dívida** (passivo) e a outra é a **opção de virar ação** (PL).')
yd2 = dc1.bottom + 30
dcd = Txt(100, yd2, 'Cia. Topa Tudo: 1.000 debêntures × R$ 100 = **100.000**   ·   valor da opção de conversão '
                    '= **15.000**', size=30, weight='m')
yb2 = yd2 + 70
bp_ = Rect(100, yb2, 1452, 100, fill=C['navy'], r=12, anim='grow')
bpt = Txt(100, yb2 + 30, 'Passivo: 85.000 (85%)', size=32, weight='b', color=C['white'], w=1452, align='center',
          anim='fade')
be_ = Rect(1562, yb2, 258, 100, fill=C['green'], r=12, anim='grow')
bet = Txt(1562, yb2 + 16, 'PL: 15.000\n(15%)', size=27, weight='b', color=C['white'], w=258, align='center', lh=1.2,
          anim='fade')
bel = Txt(1300, yb2 + 112, 'Reserva de opção de conversão', size=24, color=C['green'], weight='s', w=520,
          align='right', anim='fade')
yc2 = yb2 + 190
cl_ = Txt(100, yc2 - 40, 'Custos de 13.000, rateados na mesma proporção:', size=27, color=C['muted'], weight='m')
cp_ = Rect(100, yc2, 1452, 72, fill=(110, 140, 176, 255), r=12, anim='grow')
cpt = Txt(100, yc2 + 20, '11.050 no passivo (85%)', size=28, weight='b', color=C['white'], w=1452, align='center',
          anim='fade')
ce_ = Rect(1562, yc2, 258, 72, fill=(96, 168, 126, 255), r=12, anim='grow')
cet = Txt(1562, yc2 + 20, '1.950 no PL', size=26, weight='b', color=C['white'], w=258, align='center', anim='fade')
sc.b('A debênture conversível pode virar ações. É um instrumento composto, pelo CPC 39: parte dívida, parte '
     'patrimônio.', dc1)
sc.b('Na Cia. Topa Tudo, são 100 mil captados, e a opção de conversão vale 15 mil. Passivo de 85 mil; e 15 mil na '
     'reserva de opção, no PL.', dcd, (bp_, 'w:Passivo'), (bpt, 'w:Passivo'), (be_, 'w:reserva'), (bet, 'w:reserva'),
     (bel, 'w:reserva'))
sc.b('Os custos de 13 mil são rateados igual: 11.050 no passivo, e 1.950 no PL.', cl_, (cp_, 'w:11'), (cpt, 'w:11'),
     (ce_, 'w:1.950'), (cet, 'w:1.950'))

# ---- 2.8 Debênture conversível — lançamentos
sc = add(Scene(S48, 'Debênture conversível: os lançamentos da emissão',
               desc='Lançamentos 1 a 3 da emissão; passivo líquido 73.950 e PL 13.050; na conversão, tudo vira '
                    'capital social.'))
wh, wr_ = journal(100, 176, [
    ('1', 'D', 'Caixa', 100000), ('', 'C', 'Debêntures conversíveis', 100000),
    ('2', 'D', 'Deságio / encargos a apropriar (redutora do passivo)', 15000),
    ('', 'C', 'Reserva de opção de conversão (PL)', 15000),
    ('3', 'D', 'Custos de transação a apropriar (redutora do passivo)', 11050),
    ('3', 'D', 'Reserva de opção de conversão (custos no PL)', 1950), ('', 'C', 'Caixa', 13000)],
    widths=(70, 1030, 310, 310), rh=50)
wg = green_box(100, 176 + 50 * 8 + 24, 1720, size=30, pad=18,
               s='Passivo líquido = 100.000 − 15.000 − 11.050 = **{g}73.950{/}**   ·   PL = 15.000 − 1.950 = '
                 '**{g}13.050{/}**')
wcv = card(100, wg.bottom + 18, 1720, bar=C['navy'], size=29, pad=18,
           s='Na **conversão** em ações, passivo e reserva **viram capital social**.')
sc.b('Os lançamentos. Um: Caixa contra Debêntures conversíveis.', wh, (wr_[0], 'w:Caixa'), (wr_[1], 'w:Debêntures'))
sc.b('Dois: Deságio a apropriar contra Reserva de opção de conversão.', (wr_[2], 'w:Deságio'), (wr_[3], 'w:Reserva'))
sc.b('Três: os custos, rateados, contra Caixa.', (wr_[4], 'w:custos'), (wr_[5], 'w:rateados'), (wr_[6], 'w:Caixa'))
sc.b('Passivo líquido de 73.950, e PL de 13.050. Na conversão, tudo vira capital social.', wg, (wcv, 'w:conversão'))

# ---- 2.9 Reestruturação — lógica
sc = add(Scene(S48, 'Reestruturação de dívida: o teste dos 10%',
               desc='Pergunta-chave e os quatro passos do teste (CPC 48, item B3.3.6 e item 3.3.2).'))
rq = obs_box(100, 176, 1720, size=31, pad=20,
             s='A empresa renegociou com o banco. A dívida é **a mesma, só ajustada**, ou **virou outra**?')
r1 = card(100, rq.bottom + 22, 1720, bar=C['navy'], size=29, pad=18,
          s='**1.** Calcule o **valor presente** dos **novos** fluxos, usando a taxa efetiva **original**.')
r2 = card(100, r1.bottom + 14, 1720, bar=C['navy'], size=29, pad=18,
          s='**2.** Compare com o **saldo da dívida antiga**.')
r3 = Box(100, r2.bottom + 14, 1720, None, bar=C['green'], border=C['green'], fill=C['green_bg'], size=29, pad=18,
         s='**3.** Diferença **menor que 10%** → **modificação**: ajusta a dívida, mantém a taxa efetiva, ganho ou '
           'perda no resultado.')
r4 = Box(100, r3.bottom + 14, 1720, None, bar=C['orange'], border=C['orange'], fill=C['orange_bg'], size=29, pad=18,
         s='**4.** Diferença de **10% ou mais** → **extinção**: baixa a dívida antiga, reconhece a nova pelo valor '
           'justo, com nova taxa efetiva; ganho ou perda no resultado.')
rc = Txt(100, r4.bottom + 12, 'CPC 48, item B3.3.6 (teste dos 10%) e item 3.3.2', size=24, color=C['muted'])
sc.b('Por último, reestruturação de dívida: a dívida renegociada é a mesma, ou virou outra? Use o teste dos 10%.', rq,
     (rc, 'w:teste'))
sc.b('Um: traga os novos fluxos a valor presente, ou seja, ao valor de hoje, pela taxa efetiva original.', r1)
sc.b('Dois: compare com o saldo da dívida antiga.', r2)
sc.b('Menos de 10%: modificação. Ajusta a dívida e mantém a taxa.', r3)
sc.b('10% ou mais: extinção. Baixa a antiga e reconhece a nova pelo valor justo, com nova taxa. Ganho ou perda, '
     'sempre no resultado.', r4)

# ---- 2.10 Reestruturação — Cias A e B
sc = add(Scene(S48, 'Teste dos 10%: Cias A e B (Banco Amigo)',
               desc='Régua de 0% a 30% com a linha de 10%; Cia A em 1,78% (modificação) e Cia B em 26,8% '
                    '(extinção).'))
ra = card(100, 176, 1720, size=29, pad=18, bar=C['navy'],
          s='Dívida antiga das duas companhias (02/01/X2): saldo de **90.708,87**   ·   taxa efetiva original: '
            '**6% ao ano**')
GX0, GX1 = 200, 1720
GY = 470


def gx(pct):
    return GX0 + (GX1 - GX0) * pct / 30


def draw_gauge(img, d):
    oy = 330  # topo do sprite
    y = GY - oy
    d.rounded_rectangle((gx(0) - 100, y - 26, gx(10) - 100, y + 26), radius=10, fill=(228, 243, 233, 255))
    d.rounded_rectangle((gx(10) - 100, y - 26, gx(30) - 100, y + 26), radius=10, fill=(255, 240, 222, 255))
    d.line((gx(0) - 100, y, gx(30) - 100, y), fill=C['navy'], width=4)
    for p in range(0, 31, 5):
        x = gx(p) - 100
        d.line((x, y - 12, x, y + 12), fill=C['navy'], width=3)
        d.text((x, y + 44), f'{p}%', font=font(24, 'm'), fill=C['muted'], anchor='mm')
    d.text(((gx(0) + gx(10)) / 2 - 100, y + 84), 'modificação', font=font(26, 'b'), fill=C['green'], anchor='mm')
    d.text(((gx(10) + gx(30)) / 2 - 100, y + 84), 'extinção', font=font(26, 'b'), fill=C['orange'], anchor='mm')
    x10 = gx(10) - 100
    d.line((x10, y - 70, x10, y + 30), fill=C['orange'], width=6)
    d.text((x10, y - 86), 'limite: 10%', font=font(26, 'b'), fill=C['orange'], anchor='mm')


gauge = Custom(100, 330, 1720, 270, draw_gauge, anim='fade')


def marker(pct, label, col):
    x = gx(pct)

    def fn(img, d):
        d.ellipse((60 - 16, 110 - 16, 60 + 16, 110 + 16), fill=col, outline=C['white'], width=4)
        d.line((60, 44, 60, 92), fill=col, width=4)
    dot = Custom(x - 60, GY - 110, 120, 130, fn, anim='pop')
    pill = Pill(x, GY - 118 - 44, label, size=26, bg=col, align='center')
    return dot, pill


mA = marker(1.78, 'Cia A · 1,78%', C['green'])
mB = marker(26.8, 'Cia B · 26,8%', C['orange'])
ca_ = card(100, 600, 840, title='Cia A → modificação', title_color=C['green'], title_size=31, border=C['green'],
           size=26, lh=1.45,
           s='VP da dívida nova a 6%: **89.091,91**\nDiferença: 1.616,96 = **1,78%**\nTaxa continua **6%** · ganho '
             'de **1.616,96**')
cb_ = card(980, 600, 840, title='Cia B → extinção', title_color=C['orange'], title_size=31, border=C['orange'],
           size=26, lh=1.45,
           s='VP dos novos fluxos a 6%: **66.392,07**\nDiferença: **26,8%**\nNova taxa efetiva **7,40%** · ganho '
             'de **18.208,87**')
sc.b('No Banco Amigo, as Cias A e B tinham a mesma dívida antiga, com taxa efetiva de 6%.', ra, (gauge, 'end'))
sc.b('Na Cia A, os novos fluxos a 6% ficam só 1,78% abaixo do saldo antigo. Menos de 10%: modificação, com ganho no '
     'resultado.', (mA[0], 'w:1,78'), (mA[1], 'w:1,78'), (ca_, 'w:modificação'))
sc.b('Na Cia B, a diferença é de 26,8%. Extinção: dívida nova, com nova taxa efetiva, de 7,40%.',
     (mB[0], 'w:diferença'), (mB[1], 'w:diferença'), (cb_, 'w:Extinção'))
sc.b('Guarde a lógica: valor presente pela taxa original, compara, e vê se passou de 10%.')

# ============================================================ BLOCO 3
add(block_card(3, 'Estudo de caso integrado', 'Cia. Progresso Industrial S.A. · DRE e LALUR',
               'Bloco 3: o caso integrado da Cia. Progresso Industrial, onde as duas normas se encontram.',
               'Bloco 3 · Caso integrado'))

# ---- 3.1 As quatro operações
sc = add(Scene(S3, 'Cia. Progresso Industrial: as quatro operações',
               desc='Tabela com as quatro operações (duas do CPC 48 e duas do CPC 31), tratamento contábil e fiscal.'))
pdh = Box(100, 172, 1720, 60, s='Lucro antes das operações: **500.000**   ·   IR/CSLL: **30%**', size=30, pad=10,
          valign='center')
CO = [(100, 620), (720, 520), (1240, 580)]
hdr = [Row(x, 248, [(w, 'left')], [t], h=46, size=26, fill=C['head_bg'], color=C['navy'], weight='b', anim='fade',
           count=False) for (x, w), t in zip(CO, ['Operação', 'Tratamento contábil', 'Tratamento fiscal'])]
ops = [
    ('**1 · Títulos VJR** (negociação): 1.000 × 100 → cotação 115', 'Ganho de VJ de **15.000** na DRE',
     'Não tributa até a venda, se controlado em subconta (Lei 12.973/2014, art. 13) → **exclusão** de 15.000 → '
     'passivo fiscal diferido de **4.500**'),
    ('**2 · Debêntures** 200.000; custos 20.000; líquido 180.000; taxa efetiva 10%',
     'Despesa financeira = 180.000 × 10% = **18.000**', 'Dedutível pela competência → sem ajuste'),
    ('**3 · Galpão:** VC 300.000 (custo 400.000); VJ líquido 260.000',
     'Reclassifica para ANCMV; perda por impairment de **40.000**',
     'Indedutível até a venda (art. 32) → **adição** de 40.000 → ativo fiscal diferido de **12.000**'),
    ('**4 · Maquinário** já em ANCMV por 80.000; vendido por 95.000 líquido', 'Ganho de **15.000**',
     'Tributável → sem ajuste'),
]
cells = []
for i, row in enumerate(ops):
    y = 294 + i * 132
    fill = C['card'] if i % 2 == 0 else C['row_alt']
    cells.append([Row(x, y, [(w, 'left')], [t], h=132, size=24, fill=fill, border=C['border'], lh=1.3)
                  for (x, w), t in zip(CO, row)])
sc.b('Lucro de 500 mil antes de quatro operações, e alíquota de 30%.', pdh, *[(h, 0.5) for h in hdr])
sc.b('Um: títulos no VJR, com ganho de valor justo de 15 mil. Só tributa na venda: exclusão no LALUR, e passivo '
     'fiscal diferido.', cells[0][0], (cells[0][1], 'w:ganho'), (cells[0][2], 'w:Só'))
sc.b('Dois: debêntures, com despesa financeira de 18 mil, dedutível.', cells[1][0], (cells[1][1], 'w:despesa'),
     (cells[1][2], 'w:dedutível'))
sc.b('Três: o galpão vai para mantido para venda, com perda de 40 mil. Indedutível: adição, e ativo fiscal diferido.',
     cells[2][0], (cells[2][1], 'w:perda'), (cells[2][2], 'w:Indedutível'))
sc.b('Quatro: o maquinário à venda é vendido com ganho de 15 mil, tributável.', cells[3][0], (cells[3][1], 'w:ganho'),
     (cells[3][2], 'w:tributável'))

# ---- 3.2 DRE e LALUR
sc = add(Scene(S3, 'Montando a DRE e o LALUR',
               desc='DRE à esquerda e LALUR à direita, montados linha a linha, com setas ligando a perda por '
                    'impairment à adição, o ganho de VJ à exclusão e o IR corrente de volta à DRE; conferência.'))
cD = [(600, 'left'), (220, 'right')]
RH = 50
dre_h = Row(100, 178, cD, ['DRE', 'Valor'], h=RH, size=27, fill=C['head_bg'], color=C['navy'], weight='b',
            anim='fade', count=False)
dre_data = [('Resultado antes das operações', N(500000)), ('(+) Ganho na venda de ANCMV', N(15000)),
            ('(−) Perda por impairment', N(40000, paren=True)), ('(+) Ganho com valor justo', N(15000)),
            ('(−) Despesa financeira – debêntures', N(18000, paren=True)),
            ('**(=) LAIR**', N(472000, bold=True)), ('(−) IR/CSLL corrente', N(149100, paren=True)),
            ('(+) IR/CSLL diferido líquido', N(7500)), ('**{g}(=) Lucro líquido{/}**', N(330400, bold=True,
                                                                                      color=C['green']))]
DY = 178 + RH
dre_r = [Row(100, DY + i * RH, cD, [a, b], h=RH, size=27, fill=C['card'] if i % 2 == 0 else C['row_alt'],
             border=C['border']) for i, (a, b) in enumerate(dre_data)]
lal_h = Row(1000, 178, cD, ['LALUR', 'Valor'], h=RH, size=27, fill=C['head_bg'], color=C['navy'], weight='b',
            anim='fade', count=False)
lal_data = [('LAIR', N(472000)), ('(+) Adição: perda por impairment', N(40000)),
            ('(−) Exclusão: ganho de valor justo', N(15000, paren=True)), ('**(=) Lucro real**', N(497000, bold=True)),
            ('**IR/CSLL corrente (30%)**', N(149100, bold=True))]
lal_r = [Row(1000, DY + i * RH, cD, [a, b], h=RH, size=27, fill=C['card'] if i % 2 == 0 else C['row_alt'],
             border=C['border']) for i, (a, b) in enumerate(lal_data)]


def rowy(i):
    return DY + i * RH + RH / 2


hd2 = Hi(96, DY + 2 * RH - 3, 828, RH + 6, color=C['orange'], fill_alpha=26)
hl1 = Hi(996, DY + 1 * RH - 3, 828, RH + 6, color=C['orange'], fill_alpha=26)
ad = Arrow(928, rowy(2), 992, rowy(1), color=C['orange'], width=5, head=16)
hd3 = Hi(96, DY + 3 * RH - 3, 828, RH + 6, color=C['navy2'], fill_alpha=26)
hl2 = Hi(996, DY + 2 * RH - 3, 828, RH + 6, color=C['navy2'], fill_alpha=26)
ex = Arrow(928, rowy(3), 992, rowy(2), color=C['navy2'], width=5, head=16)
ir_ = Arrow(992, rowy(4), 928, rowy(6), color=C['green'], width=5, head=16)
conf = green_box(1000, DY + 5 * RH + 30, 820, title='Conferência', title_size=30, size=25, lh=1.45, pad=20,
                 s='Diferido líquido = 12.000 (ativo) − 4.500 (passivo) = **+7.500**\nIR total = 149.100 − 7.500 = '
                   '**141.600**\n= 30% × 472.000. **{g}Bate!{/}**')
sc.b('Na DRE: 500 mil, mais o ganho do maquinário, menos o impairment, mais o valor justo, e menos a despesa '
     'financeira.', dre_h, (dre_r[0], 'w:500'), (dre_r[1], 'w:mais'), (dre_r[2], 'w:menos'), (dre_r[3], 'w:valor'),
     (dre_r[4], 'w:despesa'))
sc.b('LAIR, o lucro antes do imposto: 472 mil.', dre_r[5])
sc.b('No LALUR, somamos a perda de 40 mil, que o fisco não aceita agora.', lal_h, (lal_r[0], 0.2),
     (hd2, 'w:somamos'), (ad, 'w:somamos'), (hl1, 'w:perda'), (lal_r[1], 'w:perda'))
sc.b('E tiramos o ganho de valor justo, que só será tributado na venda.', hd3, (ex, 0.3), (hl2, 0.6), (lal_r[2], 0.6))
sc.b('Lucro real: 497 mil. Imposto corrente, a 30%: 149.100.', (lal_r[3], 0.1), (lal_r[4], 'w:Imposto'))
sc.b('Na DRE, entram o corrente e o diferido líquido, de 7.500. Lucro líquido: 330.400.', ir_, (dre_r[6], 0.3),
     (dre_r[7], 'w:diferido'), (dre_r[8], 'w:Lucro'))
sc.b('Conferência: o imposto total, 141.600, é exatamente 30% do LAIR. Bate!', conf)

# ============================================================ BLOCO 4
add(block_card(4, 'Pegadinhas de prova', 'As que mais caem, uma por vez',
               'Bloco 4: as pegadinhas que mais caem. Uma por vez.', 'Bloco 4 · Pegadinhas'))


def traps(title, items, start_n):
    sc = Scene(S4, title, desc='Lista de pegadinhas (laranja) e o certo (verde), uma por vez.')
    hl = Txt(100, 168, 'PEGADINHA', size=24, weight='b', color=C['orange'], anim='fade')
    hr = Txt(980, 168, 'O CERTO', size=24, weight='b', color=C['green'], anim='fade')
    n = len(items)
    step = 106 if n >= 6 else 124
    hh = step - 14
    first = True
    for i, (trap, ok, narr) in enumerate(items):
        y = 208 + i * step
        lb = Box(100, y, 840, hh, s=trap, size=27, fill=C['orange_bg'], border=(240, 196, 150, 255), valign='center',
                 pad=16, shadow=False, anim='left')
        ar = Txt(940, y + hh / 2 - 22, '→', size=36, weight='b', color=C['muted'], w=40, align='center', anim='fade')
        rb = Box(980, y, 840, hh, s=ok, size=27, fill=C['green_bg'], border=C['green'], valign='center', pad=16,
                 shadow=False, anim='left')
        shows = [lb, (ar, 'w:certo'), (rb, 'w:certo')]
        if first:
            shows = [hl, hr] + shows
            first = False
        sc.b(narr, *shows, gap=0.35)
    return sc


add(traps('Pegadinhas do CPC 31', [
    ('“Mensura pelo **maior** valor” ou “pelo valor justo”',
     'Pelo **menor** entre o valor contábil e o VJ − despesas de venda',
     'Mensura pelo maior valor, ou pelo valor justo. O certo: pelo menor, entre o valor contábil e o valor justo menos '
     'despesas.'),
    ('“Continua depreciando até vender”', 'A depreciação **para** na reclassificação',
     'Continua depreciando até vender. O certo: a depreciação para.'),
    ('“Ganho de valorização sem limite”', 'Ganho **só até a perda** já reconhecida',
     'Ganho sem limite. O certo: só até a perda já reconhecida.'),
    ('“Basta a intenção de vender”', 'Precisa de **disponibilidade imediata** e venda **altamente provável**',
     'Basta a intenção. O certo: disponibilidade imediata e venda altamente provável.'),
    ('Mostrar ativo e passivo da venda **compensados**', '**Linhas separadas**, sem compensar',
     'Ativo e passivo compensados. O certo: linhas separadas.'),
    ('Operação descontinuada **antes** do IR', 'Linha única **após** o IR',
     'Descontinuada antes do IR. O certo: linha única, depois do IR.'),
], 1))
add(traps('Pegadinhas do CPC 48', [
    ('Classificação pela “**intenção**” da entidade', 'Pelo **modelo de negócios** + fluxos contratuais',
     'Classificação pela intenção. O certo: pelo modelo de negócios e pelos fluxos.'),
    ('Juros **nominais** no custo amortizado', 'Juros **efetivos**',
     'Juros nominais no custo amortizado. O certo: juros efetivos.'),
    ('Despesa antecipada é ativo financeiro', '**Não é**: dá direito a serviço, não a dinheiro',
     'Despesa antecipada é ativo financeiro. O certo: não é; dá direito a serviço.'),
    ('Variação do VJORA vai para a **DRE**', 'Vai para o **PL (AAP)**; os juros vão para a DRE',
     'Variação do VJORA na DRE. O certo: no PL, em Ajustes de Avaliação Patrimonial.'),
    ('Custos de transação no VJR **entram no ativo**', 'No VJR, vão para a **despesa**',
     'Custos de transação do VJR no ativo. O certo: vão para a despesa.'),
], 7))

# ============================================================ QUIZ
sc = add(Scene(S5, 'Mini-quiz: 5 perguntas', chapter='Mini-quiz',
               desc='Instruções do quiz: pense durante a contagem de 5 segundos.'))
qi = card(100, 200, 1720, bar=C['navy'], size=36, pad=34,
          s='Leia a pergunta, pense durante a **contagem de 5 segundos**, e depois confira a **resposta** e o '
            '**porquê**.')
sc.b('Mini-quiz: cinco perguntas das listas. Depois de cada uma, 5 segundos para pensar.', qi)

QUIZ = [
    ('CPC 31 · questão 3 (Exame CFC 02/2025)',
     'Equipamento 1: valor contábil de **500.000** e valor justo líquido de **750.000**. Equipamento 2: valor contábil '
     'de **1.500.000** e valor justo líquido de **1.250.000**. Os dois passam a ser mantidos para venda. Por quanto '
     'fica cada um?',
     'Pergunta 1. Equipamento 1: contábil de 500 mil, valor justo líquido de 750 mil. Equipamento 2: contábil de 1,5 '
     'milhão, valor justo líquido de 1,25 milhão. Por quanto fica cada um?',
     'Eq. 1 = 500.000 · Eq. 2 = 1.250.000',
     'Cada ativo é medido separadamente, pelo **menor** valor. Eq. 1: não se reconhece o ganho de 250.000. Eq. 2: '
     'perda de **250.000** no resultado.',
     'Resposta: 500 mil e 1.250.000. Cada um pelo menor valor: o primeiro não reconhece ganho; o segundo tem perda de '
     '250 mil.'),
    ('CPC 31 · questão 10 (FGV/ALE-GO 2026)',
     'Um terreno com valor contábil de **98.000** é usado como estacionamento até **01/07/2026**, e só será vendido '
     'depois disso. O valor justo líquido é **110.000**. Em **31/12/2025**, onde e por quanto ele fica?',
     'Pergunta 2. Terreno de 98 mil, usado como estacionamento até julho de 2026, e vendido só depois. Valor justo '
     'líquido: 110 mil. Onde fica, em dezembro de 2025?',
     'No Imobilizado, por 98.000',
     'Ainda está em uso: **não está disponível para venda imediata** (item 7). O valor justo maior não muda nada.',
     'Resposta: no Imobilizado, por 98 mil. Ainda está em uso, então não está disponível para venda imediata. Item 7.'),
    ('CPC 48 · questão 1 (CFC 2018/2)',
     'Um título “disponível para venda” (nome antigo do VJORA) custou **50.000**, rendeu **4.000** de juros e vale '
     '**58.000** no mercado. Quanto está em Ajustes de Avaliação Patrimonial no momento da venda?',
     'Pergunta 3. Título disponível para venda, o antigo VJORA: custo de 50 mil, juros de 4 mil, mercado a 58 mil. '
     'Quanto está no AAP?',
     '4.000',
     'Custo amortizado = 50.000 + 4.000 de juros (no resultado) = 54.000. VJ 58.000 → diferença de **4.000** no AAP '
     '(PL). Na venda, esses 4.000 saem do AAP e vão para o resultado.',
     'Resposta: 4 mil. Custo amortizado de 54 mil, valor justo de 58 mil: a diferença fica no PL e, na venda, vai '
     'para o resultado.'),
    ('CPC 48 · questão 2 (CFC 2019/1)',
     'Lucro líquido de **20.000**. Ajuste positivo de valor justo de **2.500**, com tributos de **30%**. Qual é o '
     'resultado abrangente?',
     'Pergunta 4. Lucro líquido de 20 mil, ajuste positivo de valor justo de 2.500, tributos de 30%. Qual o resultado '
     'abrangente?',
     '21.750',
     'Lucro líquido + outros resultados abrangentes **líquidos de tributos**: 20.000 + 2.500 × (1 − 0,30) = 20.000 + '
     '1.750 = **21.750**.',
     'Resposta: 21.750. São 20 mil, mais 2.500 vezes 70%, que dá 1.750.'),
    ('CPC 48 · questão 15 (FCM/IF-BA 2022)',
     'Título de **10.000** a **5% ao ano**, classificado como **VJORA**. Em 31/12, o valor justo é **10.300**. Qual o '
     'saldo em Ajustes de Avaliação Patrimonial?',
     'Pergunta 5. Título de 10 mil, a 5% ao ano, no VJORA, com valor justo de 10.300. Qual o saldo do AAP?',
     '200, saldo devedor',
     'Custo amortizado = 10.000 + 500 de juros (no resultado) = 10.500. VJ 10.300 → ajuste de **−200** no AAP. É '
     'devedor porque **reduz o PL**.',
     'Resposta: 200, devedor. O custo amortizado é 10.500, e o valor justo, 10.300. O ajuste de menos 200 reduz o PL.'),
]
for i, (src, qtxt, qsay, ans, why, asay) in enumerate(QUIZ):
    sc = add(Scene(S5, f'Pergunta {i + 1} de 5',
                   desc=f'Pergunta da lista ({src}), contagem regressiva de 5 s e resposta em verde.'))
    qb_ = Box(100, 176, 1720, None, title=src, title_size=27, title_color=C['navy2'], s=qtxt, size=35, lh=1.38,
              bar=C['navy'], pad=30)
    cd = Countdown(960, qb_.bottom + 150, 84, secs=5)
    an = Box(100, qb_.bottom + 26, 1720, None, title='Resposta: ' + ans, title_size=38, title_color=C['green'], s=why,
             size=30, fill=C['green_bg'], border=C['green'], bar=C['green'], pad=26, anim='pop')
    sc.b(qsay, qb_)
    sc.b('', cd, pause=5.0, gap=0.0)
    sc.b(asay, an, hide=[cd], gap=0.8)

# ============================================================ ENCERRAMENTO
sc = add(Scene(S6, 'Recapitulação em 5 frases', chapter='Encerramento',
               desc='Cinco cartões numerados com a recapitulação.'))
rec = [
    ('Ativo mantido para venda vai para o **Circulante**, pelo **menor** entre o valor contábil e o VJ − despesas de '
     'venda.',
     'Um: o ativo mantido para venda vai para o Circulante, pelo menor entre valor contábil e valor justo menos '
     'despesas.'),
    ('Depois disso, a **depreciação para**, e o ganho só reverte **até a perda** já reconhecida.',
     'Dois: a depreciação para, e o ganho só reverte até a perda reconhecida.'),
    ('O impairment é **adição** no LALUR e gera **ativo fiscal diferido**; na venda, vira **exclusão**.',
     'Três: o impairment é adição no LALUR e gera ativo fiscal diferido; na venda, vira exclusão.'),
    ('Ativo financeiro: **modelo de negócios + fluxos** → custo amortizado, VJORA ou VJR.',
     'Quatro: ativo financeiro se classifica pelo modelo de negócios e pelos fluxos.'),
    ('Passivo financeiro: **custo amortizado pela taxa efetiva**; na reestruturação, o **teste dos 10%** separa '
     'modificação de extinção.',
     'Cinco: passivo financeiro fica no custo amortizado, pela taxa efetiva; e o teste dos 10% separa modificação de '
     'extinção.'),
]
y = 176
sc.b('Para fechar, cinco frases.')
for i, (s, narr) in enumerate(rec):
    bx = Box(100, y, 1720, None, s=f'**{i + 1}.**  ' + s, size=30, bar=C['navy'], pad=20)
    sc.b(narr, bx)
    y = bx.bottom + 14

sc = add(Scene(kind='card', chapter=None, desc='Encerramento.'))
fin = Txt(0, 380, 'Bons estudos e boa prova!', size=88, weight='b', color=C['navy'], w=1920, align='center',
          anim='pop')
fsub = Txt(0, 520, 'Fonte: Resumo e Exercícios resolvidos — CPC 31 e CPC 48 · Contabilidade Avançada II · UFG',
           size=28, color=C['muted'], w=1920, align='center', anim='fade')
sc.b('Bons estudos, e boa prova!', fin, (fsub, 0.6), gap=1.6)
