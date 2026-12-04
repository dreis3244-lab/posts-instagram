import json,sys
# Semana 24/12 a 30/12/2026 (35 carrosseis, 5 por dia: 08h, 11h, 14h, 19h, 21h)
HT='#tiktokshop #shopee #instagramshop #livesell #vendasonline #empreendedorismo'
HIA=HT+' #ia'
AV='Os resultados variam de pessoa para pessoa e dependem de constância, produto e execução. Confira sempre as regras atuais de cada plataforma.'
def J(slug,slides,cap,tags=HT,av=False):
    c=cap+('\n\n'+AV if av else '')
    return {'slug':slug,'slides':slides,'cap':c+'\n\nCurta, salve e siga @{H} para mais conteúdo de TikTok Shop, Shopee, Instagram Shop e IA.\n\n'+tags}
def end(t,b,cta=None):
    d={'t':t,'b':b,'follow':True}
    if cta:d['cta']=cta
    return d
jobs=[]
def add(day,slot,j):
    j['d']=day;j['slot']=slot;j['n']=slot;jobs.append(j)
def steps(slug,k,t,b,st,cap,et,eb,cta=None,tags=HT,av=False):
    s=[{'k':k,'t':t,'b':b}]
    for i,(a,c) in enumerate(st):s.append({'k':'Passo %d'%(i+1),'t':a,'b':c})
    s.append(end(et,eb,cta))
    return J(slug,s,cap,tags,av)
def lst(slug,k,t,items,cap,et,eb,cta=None,tags=HT,src=None,cb='',tip=None):
    s=[{'k':k,'t':t,'b':cb},{'l':'list','k':'Veja','t':'Em *poucos* passos','items':[{'a':str(i+1),'t':x} for i,x in enumerate(items)]}]
    if tip:s.append({'k':tip[0],'t':tip[1],'b':tip[2]})
    s.append(end(et,eb,cta))
    if src:s[1]['src']=src
    return J(slug,s,cap,tags)
def enq(slug,q,opts,cap):
    return J(slug,[{'k':'Enquete','t':q,'b':'Comente a letra'},{'l':'enquete','k':'Escolha','t':'Qual é a *sua*?','b':'\n'.join(opts)},{'k':'Próximo post','t':'Eu respondo a *mais votada*','b':'Conte nos comentários qual é a sua letra e por quê.'},end('Comente a sua ^letra^','Curta, salve e siga para ver a resposta.')],cap)
def quiz(slug,q,qb,opts,ans_t,ans_b,lic_t,lic_b,cap,et='Você ^acertou^?',eb='Comente a letra que você marcou.'):
    return J(slug,[{'k':'Quiz','t':q,'b':qb},{'l':'enquete','k':'Escolha','t':'Qual é a *resposta*?','b':'\n'.join(opts)},{'k':'Resposta','t':ans_t,'b':ans_b},{'k':'Lição','t':lic_t,'b':lic_b},end(et,eb)],cap)

def ia(slug,t,b,st,cap):
    return steps(slug,'IA para vendedor',t,b,st,cap,'Quer mais ^prompts^ prontos?','Comente a palavra abaixo e eu te chamo no direct.','PROMPT',HIA)
def news(slug,k,t,sub,items,src,ctx,para,cap,cta='LIVE',et='Quer aprender a ^vender em live^?'):
    return J(slug,[{'k':k,'t':t,'b':sub},
      {'l':'list','k':'Os números','t':'O que a matéria *mostrou*','items':[{'a':a,'t':x} for a,x in items],'src':src},
      {'k':'Como ler','t':ctx[0],'b':ctx[1],'src':src},
      {'k':'Para você','t':para[0],'b':para[1]},
      end(et,'Comente a palavra abaixo e eu te chamo no direct.',cta)],cap,HT,av=True)

# ===================== QUI 24/12 =====================
D='2026-12-24'
S='Fonte: Meio & Mensagem (30/11/2026)'
add(D,'0800',news('novidade-black-friday-2026-pedidos-sobem-ticket-cai','Novidade: Black Friday 2026','Black Friday 2026: ^mais pedidos^, ticket menor','Levantamento Neotrust/Confi sobre a sexta, 27/11',
 [('R$ 5,45 bi','Faturamento do e-commerce na sexta, alta de 3% sobre 2025'),('10,49 mi','Pedidos no dia, alta de 10,5%'),('R$ 519,79','Ticket médio, queda de 5,5% (era R$ 549,83)')],S,
 ('Amostra de *lojas parceiras*','O dado vem da Neotrust, com mais de 7 mil lojas parceiras. Não é o e-commerce inteiro.'),
 ('Ticket menor *pede atenção*','Mais pedidos com compra média menor. Kits e combos honestos podem ajudar a aumentar o valor do pedido.'),
 'Na Black Friday de 2026, o e-commerce faturou R$ 5,45 bi na sexta (alta de 3%), com 10,49 milhões de pedidos (alta de 10,5%) e ticket médio de R$ 519,79 (queda de 5,5%), segundo a Neotrust. Amostra de lojas parceiras. Fonte: Meio & Mensagem (30/11/2026). Comente LIVE.'))
add(D,'1100',steps('live-vespera-de-natal-sem-correria','Passo a passo de live','Live na ^véspera^ de Natal, sem correria','Se você for transmitir hoje',
 [('Seja breve','Faça uma live curta, com um ou dois produtos. Ninguém quer assistir muito tempo hoje.'),
  ('Fale só o que confirmou','Não prometa entrega para hoje. Diga apenas o que você conferiu no prazo da plataforma.'),
  ('Agradeça de verdade','Feche citando quem comentou e dizendo quando você volta a transmitir.')],
 'Como fazer uma live curta na véspera de Natal em 3 passos: ser breve, falar só do que confirmou e agradecer. Salve.','Salve e ^use^ hoje','E me conta se você vai ao ar.'))
add(D,'1400',ia('ia-checklist-do-recesso-da-loja','Checklist do ^recesso^ da loja com IA','Para descansar sem deixar a loja solta',
 [('Liste o que existe','Anote pedidos em aberto, mensagens, anúncios e prazos de postagem.'),
  ('Use este prompt','Monte um checklist para eu deixar minha loja online organizada durante o recesso de fim de ano, com tarefas de antes, durante e depois.'),
  ('Adapte e confira','Ajuste o que não serve para o seu caso e confirme as regras da plataforma.')],
 'Como usar IA para montar o checklist do recesso da sua loja em 3 passos. Confira as regras da plataforma. Comente PROMPT.'))
add(D,'1900',enq('enquete-como-vai-passar-o-natal','Como vai ser o seu Natal na loja?',['Vou vender normalmente','Vou vender menos, com calma','Vou pausar tudo','Ainda não decidi'],
 'Enquete: como vai ser o seu Natal na loja? Comente a letra: A vender normalmente, B vender menos com calma, C pausar tudo ou D ainda não decidi.'))
add(D,'2100',lst('natal-pausa-com-proposito','Para refletir','Pausar também é ^planejar^',
 ['Descanse sem culpa','Deixe um aviso claro para os clientes','Anote uma ideia para janeiro'],
 'Pausar também é planejar: descanse, deixe aviso claro para os clientes e anote uma ideia para janeiro. Qual é a sua ideia?','Qual é a ^sua ideia^?','Conte nos comentários.'))

# ===================== SEX 25/12 =====================
D='2026-12-25'
S='Fonte: Varejo S.A./CNDL (01/12/2026)'
add(D,'0800',news('novidade-cndl-spc-natal-82-9-bi','Novidade: Natal 2026','Natal de 2026 deve movimentar ^R$ 82,9 bi^','Estimativa da CNDL e do SPC Brasil',
 [('R$ 82,9 bi','Movimentação estimada no comércio (a mesma pesquisa previa R$ 84,9 bi para 2025)'),('76%','Pretendem comprar presentes'),('R$ 172','Gasto médio por presente')],S,
 ('Pesquisa *com margem de erro*','Coleta na web de 28/09 a 07/10/2026, com 789 e 600 casos e margem de erro de 3,49 e 4,0 pontos.'),
 ('Intenção *não é venda*','A pesquisa mede intenção de compra. Quem se planeja e responde rápido tem mais chance de aproveitar.'),
 'A CNDL e o SPC Brasil estimam que o Natal de 2026 movimente R$ 82,9 bi no comércio brasileiro. 76% pretendem comprar presentes, com gasto médio de R$ 172 por presente. Pesquisa feita na web, com margem de erro. Fonte: Varejo S.A./CNDL (01/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('tiktok-video-curto-de-agradecimento','Passo a passo de vídeo','Vídeo curto de ^agradecimento^','Um jeito simples de manter a conexão',
 [('Grave em uma tomada só','Dez a quinze segundos, de frente, com boa luz.'),
  ('Cite o que aconteceu','Agradeça por algo concreto, como uma live, um comentário ou um cliente que voltou.'),
  ('Convide para o próximo passo','Diga quando volta e peça para seguir.')],
 'Como gravar um vídeo curto de agradecimento em 3 passos: tomada única, algo concreto e um convite. Salve.','Salve e ^grave^ o seu','E me conta quem você vai agradecer.',tags=HT))
add(D,'1400',ia('ia-resumo-do-ano-de-vendas','Resumo do ^ano^ de vendas com IA','Para entender o que funcionou',
 [('Junte os números','Anote vendas por mês, produtos mais pedidos e dúvidas mais comuns. Use só dados seus.'),
  ('Use este prompt','Com base nestes números do meu ano, liste 3 acertos, 3 pontos de melhora e 1 teste para janeiro. Não invente dados.'),
  ('Confira tudo','Compare a resposta com a sua planilha antes de decidir.')],
 'Como usar IA para resumir o seu ano de vendas e escolher um teste para janeiro, em 3 passos. Comente PROMPT.'))
add(D,'1900',J('mito-depois-do-natal-ninguem-compra',[
 {'k':'Mito ou verdade','t':'"Depois do Natal ^ninguém compra^"','b':'Vamos olhar com calma'},
 {'k':'O que pode acontecer','t':'O público ainda *pesquisa* e compra','b':'Muita gente troca presente, usa vale e planeja o começo do ano. O comportamento varia por produto.'},
 {'k':'Na prática','t':'*Teste* com pouco risco','b':'Faça uma live curta ou um vídeo e compare os números com o resto do mês.'},
 {'k':'Atenção','t':'Resultado *varia*','b':'Não há garantia de venda. Meça e decida com os seus dados.'},
 end('O que você ^testaria^?','Comente aqui embaixo.')],
 'Mito: depois do Natal ninguém compra. O comportamento varia por produto, então teste com pouco risco e compare com os seus números. Comente o que você testaria.'))
add(D,'2100',J('feliz-natal-gratidao',[
 {'k':'Feliz Natal','t':'^Obrigado^ por estar aqui','b':'Um abraço do Diego'},
 {'k':'Gratidão','t':'Cada comentário *faz diferença*','b':'Obrigado por assistir, perguntar, testar e voltar.'},
 {'k':'Hoje','t':'*Descanse*, se puder','b':'Os planos de janeiro podem esperar um dia.'},
 end('Feliz ^Natal^','Conte nos comentários como você vai passar o dia.')],
 'Feliz Natal! Obrigado por estar aqui. Descanse, se puder. Conte nos comentários como você vai passar o dia.'))

# ===================== SAB 26/12 =====================
D='2026-12-26'
S='Fonte: Olhar Digital (02/12/2026)'
add(D,'0800',J('novidade-instagram-alcance-conteudo-ia-sem-aviso',[
 {'k':'Novidade: Instagram','t':'Conteúdo realista de ^IA^ sem aviso perde alcance','b':'Meta anunciou na quarta, 2/12'},
 {'l':'list','k':'O que muda','t':'O que a matéria *descreve*','items':[{'a':'1','t':'Deixa de ser recomendado o conteúdo realista feito com IA que não foi identificado'},{'a':'2','t':'Continua visível para quem já segue o perfil'},{'a':'3','t':'Em caso de reincidência, o perfil pode perder a elegibilidade para recomendação'}],'src':S},
 {'k':'Como recuperar','t':'Adicione o aviso ou *peça revisão*','b':'A Meta reconhece que a detecção não é perfeita. A matéria não informa a data de início.','src':S},
 {'k':'Para você','t':'Usou IA? ^Avise^','b':'Se o conteúdo parece real e foi feito com IA, identifique. Foto real do seu produto continua sendo o melhor.'},
 end('Quer aprender a ^usar IA^ do jeito certo?','Comente a palavra abaixo e eu te chamo no direct.','PROMPT')],
 'O Instagram deixa de recomendar conteúdo realista feito com IA e sem identificação, segundo anúncio da Meta. Se usar IA, avise. Fonte: Olhar Digital (02/12/2026). Comente PROMPT.',HIA,av=True))
add(D,'1100',steps('shopee-trocas-e-devolucoes-depois-do-natal','Passo a passo Shopee','Trocas e devoluções depois do ^Natal^','Atendimento calmo evita confusão',
 [('Leia a política atual','Confira as regras de devolução da Shopee antes de responder.'),
  ('Responda no chat da plataforma','Seja educado, peça o que for necessário e registre tudo pelo canal oficial.'),
  ('Aprenda com o motivo','Anote por que trocaram e ajuste o anúncio ou a foto.')],
 'Como lidar com trocas e devoluções depois do Natal na Shopee em 3 passos. Confira sempre as regras atuais. Salve.','Salve e ^use^ quando precisar','E me conta a sua maior dúvida de atendimento.'))
add(D,'1400',ia('ia-resposta-para-pedido-de-troca','Resposta para pedido de ^troca^','Com ajuda da IA, sem prometer o que não pode',
 [('Tenha a política à mão','Anote o que a sua loja e a plataforma permitem.'),
  ('Use este prompt','Escreva uma resposta educada para um cliente que quer trocar um produto. Explique o passo a passo de acordo com esta política, sem prometer prazo.'),
  ('Revise e envie','Confira se a resposta bate com a regra e envie pelo canal da plataforma.')],
 'Como usar IA para responder pedidos de troca com educação e sem prometer o que não pode, em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-recompra','O que é ^recompra^?','Uma palavra para a sua rotina.',
 ['O cliente devolve o produto','O mesmo cliente compra de novo','Um desconto de despedida','Uma taxa da plataforma'],'É a *letra B*','Recompra é quando um cliente que já comprou volta e compra novamente.',
 'Cuide *depois* da venda','Atendimento claro e produto como prometido ajudam a conquistar quem volta.',
 'Quiz: o que é recompra? Resposta: B, quando o mesmo cliente compra de novo. Comente a letra que você marcou.'))
add(D,'2100',lst('tres-aprendizados-para-2027','Para refletir','Três ^aprendizados^ para levar a 2027',
 ['O que funcionou e vale repetir','O que cansou e pode sair','O que ainda não testei'],
 'Três aprendizados para levar a 2027: o que repetir, o que tirar e o que testar. Qual é o seu?','Qual é o ^seu^?','Conte nos comentários.'))

# ===================== DOM 27/12 =====================
D='2026-12-27'
S='Fonte: Times Brasil (01/12/2026)'
add(D,'0800',news('novidade-shopee-black-friday-2026-pix-e-lives','Novidade: Shopee','Shopee diz que ^Pix^ passou de 50% na Black Friday','Balanço divulgado pela própria empresa',
 [('50%+','Das transações no dia foram no Pix, segundo a Shopee'),('2x','Mais lives do que em 2025, com 4 vezes mais pedidos'),('380 mi+','Visualizações de vídeos curtos')],S,
 ('Dados da *empresa*','A Shopee não informou faturamento nem total de pedidos, só percentuais e comparações com 2025.'),
 ('Live e vídeo *vendem junto*','Mostrar o produto em uso e responder rápido ajuda o cliente a decidir.'),
 'A Shopee diz que o Pix representou mais de 50% das transações na Black Friday de 2026 e que as lives dobraram, com 4 vezes mais pedidos que em 2025. Dados da empresa, sem valores absolutos. Fonte: Times Brasil (01/12/2026). Comente LIVE.'))
add(D,'1100',steps('live-estoque-parado-com-honestidade','Passo a passo de live','Vender estoque ^parado^ com honestidade','Sem apelar nem exagerar',
 [('Escolha o item certo','Pegue produtos que ainda estão bons e dentro da validade, se houver.'),
  ('Mostre o item como ele é','Fale de tamanho, uso e cuidados com clareza. Nada de promessa.'),
  ('Seja claro na oferta','Explique o preço e o motivo da oferta. Confira as regras de promoção.')],
 'Como vender estoque parado na live com honestidade em 3 passos. Confira as regras de promoção da plataforma. Salve.','Salve e ^teste^','E me conta qual item você vai mostrar.'))
add(D,'1400',ia('ia-inventario-simples-do-estoque','Inventário simples do ^estoque^','Com IA e a sua planilha',
 [('Liste os itens','Nome, quantidade e custo. Use só dados que você conferiu.'),
  ('Use este prompt','Com esta lista de estoque, aponte itens parados, itens que acabam logo e sugira 3 ações. Não invente números.'),
  ('Confira a contagem','Refaça a contagem no físico antes de tomar decisão.')],
 'Como usar IA para organizar um inventário simples do estoque em 3 passos, sempre conferindo no físico. Comente PROMPT.'))
add(D,'1900',enq('enquete-primeira-meta-de-2027','Qual será a sua primeira meta de 2027?',['Vender todo dia','Fazer lives toda semana','Aprender IA','Organizar o estoque'],
 'Enquete: qual será a sua primeira meta de 2027? Comente a letra: A vender todo dia, B lives toda semana, C aprender IA ou D organizar o estoque.'))
add(D,'2100',J('resumo-da-semana-24-a-27-12',[
 {'k':'Resumo da semana','t':'^24 a 27/12^ em poucos pontos','b':'O que vimos e o que fazer'},
 {'l':'list','k':'Novidades','t':'O que *saiu* nas notícias','items':[{'a':'Black Friday','t':'Mais pedidos e ticket médio menor, segundo a Neotrust'},{'a':'Natal','t':'CNDL e SPC estimam R$ 82,9 bi no comércio'},{'a':'Instagram','t':'Conteúdo realista de IA sem aviso perde alcance'},{'a':'Shopee','t':'Pix passou de 50% na Black Friday, diz a empresa'}]},
 {'k':'Para os próximos dias','t':'*Um passo* para cada novidade','b':'Revise o valor do pedido, responda rápido, avise quando usar IA e descanse um pouco.'},
 end('Salve e ^envie^ para um amigo','Quem vende online precisa ver isso.')],
 'Resumo da semana: Black Friday, Natal, Instagram e Shopee. Salve e envie para um amigo que vende online.'))

# ===================== SEG 28/12 =====================
D='2026-12-28'
S='Fonte: Varejo S.A./CNDL (01/12/2026)'
add(D,'0800',news('novidade-cndl-spc-pix-51-instagram-14','Novidade: Natal 2026','Natal: ^Pix^ lidera, Instagram aparece com 14%','Outro recorte da pesquisa CNDL/SPC',
 [('51%','Pretendem pagar presentes no Pix'),('14%','Citam o Instagram como canal de compra, 9 pontos a menos que em 2025'),('9%','Citam o WhatsApp')],S,
 ('Intenção, *não* venda','São respostas de quem pretende comprar presentes, em uma base de 600 casos, com margem de erro de 4 pontos.'),
 ('Facilite o *pagamento*','Deixe as formas de pagamento claras e responda dúvidas rápido, seja no Instagram ou no chat.'),
 'Na pesquisa de Natal da CNDL e do SPC Brasil, 51% pretendem pagar presentes no Pix, e o Instagram aparece como canal de compra para 14% (9 pontos menos que em 2025). Intenção de compra, base de 600 casos. Fonte: Varejo S.A./CNDL (01/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('instagram-vitrine-organizada-para-janeiro','Passo a passo Instagram','Vitrine do Instagram ^organizada^ para janeiro','Antes de o ano virar',
 [('Revise os destaques','Deixe só os que ajudam o cliente: como comprar, prazos e dúvidas.'),
  ('Atualize a bio','Diga o que você vende e como o cliente fala com você.'),
  ('Fixe um post útil','Fixe o conteúdo que melhor explica o seu produto.')],
 'Como organizar o seu perfil do Instagram para janeiro em 3 passos: destaques, bio e post fixado. Salve.','Salve e ^revise^ o seu','E me conta o que você vai mudar.'))
add(D,'1400',ia('ia-plano-de-conteudo-de-janeiro','Plano de conteúdo de ^janeiro^ com IA','Quatro semanas, uma ideia por vez',
 [('Defina o foco','Escolha o que quer ensinar ou mostrar em janeiro.'),
  ('Use este prompt','Monte um plano de conteúdo de 4 semanas para uma loja online, com 3 posts por semana, ideias simples e sem promessas de ganho.'),
  ('Adapte à rotina','Corte o que você não consegue cumprir e comece pelo mais fácil.')],
 'Como usar IA para montar um plano de conteúdo de janeiro em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-giro-de-estoque','O que é ^giro de estoque^?','Uma ideia simples para a loja.',
 ['Velocidade de venda e reposição','O endereço do estoque','Um tipo de frete','Uma taxa de cartão'],'É a *letra A*','Giro de estoque mostra com que velocidade os produtos saem e são repostos.',
 'Use para *decidir*','Produtos parados prendem dinheiro. Acompanhe o que sai e o que fica.',
 'Quiz: o que é giro de estoque? Resposta: A, a velocidade com que o estoque é vendido e reposto. Comente a letra que você marcou.'))
add(D,'2100',lst('constancia-nao-e-pressa','Para refletir','Constância não é ^pressa^',
 ['Escolha uma ação pequena','Repita por duas semanas','Meça e ajuste'],
 'Constância não é pressa: escolha uma ação pequena, repita por duas semanas e ajuste. Qual será a sua?','Qual será a ^sua^ ação?','Conte nos comentários.'))

# ===================== TER 29/12 =====================
D='2026-12-29'
S='Fonte: Mercado&Consumo (04/12/2026)'
add(D,'0800',news('novidade-arezzo-tiktok-shop-91-por-cento-lives','Novidade: TikTok Shop','Arezzo estreia no TikTok Shop com ^live^','Pesquisa do TikTok Shop com a NielsenIQ',
 [('3 horas','Transmissão de estreia da marca no TikTok Shop'),('91%','Veem a live como a melhor forma de tirar dúvidas antes de comprar'),('67%','De quem compra em live cita ver o produto em uso')],S,
 ('Pesquisa da *plataforma*','O estudo é do TikTok Shop com a NielsenIQ. A matéria não informa amostra nem período.'),
 ('Mostre o produto *em uso*','Responda dúvidas ao vivo e mostre o item na prática. Dá para começar pequeno.'),
 'A Arezzo estreou no TikTok Shop com uma live de 3 horas. Pesquisa do TikTok Shop com a NielsenIQ aponta que 91% veem a live como a melhor forma de tirar dúvidas antes de comprar. Dados da plataforma, sem amostra informada. Fonte: Mercado&Consumo (04/12/2026). Comente LIVE.'))
add(D,'1100',steps('live-responder-duvidas-ao-vivo','Passo a passo de live','Responder dúvidas ao ^vivo^','Uma habilidade que vale treinar',
 [('Leia a pergunta em voz alta','Assim todo mundo entende e você ganha tempo para pensar.'),
  ('Mostre a resposta','Pegue o produto, mostre a medida, o material ou o uso.'),
  ('Admita o que não sabe','Se não souber, diga que vai confirmar e responda depois.')],
 'Como responder dúvidas ao vivo em 3 passos: ler a pergunta, mostrar a resposta e admitir o que não sabe. Salve.','Salve e ^treine^','E me conta a dúvida mais comum que você recebe.'))
add(D,'1400',ia('ia-roteiro-de-live-de-ano-novo','Roteiro de live de ^Ano-Novo^ com IA','Curto e organizado',
 [('Defina o objetivo','Agradecer, mostrar um produto ou avisar o que vem em janeiro.'),
  ('Use este prompt','Crie um roteiro de live de 15 minutos de fim de ano para uma loja pequena, com abertura, um produto e encerramento. Tom caloroso, sem promessas.'),
  ('Ensaie uma vez','Leia em voz alta e corte o que soar forçado.')],
 'Como usar IA para criar o roteiro de uma live curta de fim de ano em 3 passos. Comente PROMPT.'))
add(D,'1900',enq('enquete-onde-crescer-em-2027','Onde você quer crescer em 2027?',['TikTok Shop','Shopee','Instagram','Ainda estou escolhendo'],
 'Enquete: onde você quer crescer em 2027? Comente a letra: A TikTok Shop, B Shopee, C Instagram ou D ainda estou escolhendo.'))
add(D,'2100',lst('organizar-o-ano-em-4-partes','Para refletir','Organize o ano em ^4 partes^',
 ['Janeiro a março: testar','Abril a junho: ajustar','Julho a setembro: reforçar','Outubro a dezembro: colher e descansar'],
 'Organize o ano em 4 partes: testar, ajustar, reforçar e colher. Em qual parte você está?','Em qual parte você ^está^?','Conte nos comentários.'))

# ===================== QUA 30/12 =====================
D='2026-12-30'
S='Fonte: Meio & Mensagem (30/11/2026)'
add(D,'0800',news('novidade-black-friday-2026-categorias-beleza-mais-21-por-cento','Novidade: Black Friday 2026','Black Friday: ^beleza^ cresceu 21,2%','Categorias na sexta, 27/11, segundo a Neotrust',
 [('+21,2%','Beleza e perfumaria, com R$ 293,2 mi'),('+6,1%','Eletrodomésticos, com R$ 794,1 mi'),('-18,4%','Eletrônicos, e informática com -13,9%')],S,
 ('Lojas *parceiras*','Dados da Neotrust, com mais de 7 mil lojas parceiras. Não representam todo o e-commerce.'),
 ('Olhe a *sua* categoria','Compare o seu mês com o mesmo período do ano passado. Mercado não é o seu caixa.'),
 'Na Black Friday de 2026, beleza e perfumaria cresceram 21,2% (R$ 293,2 mi) e eletrodomésticos 6,1% (R$ 794,1 mi), enquanto eletrônicos caíram 18,4%, segundo a Neotrust, em amostra de lojas parceiras. Fonte: Meio & Mensagem (30/11/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('shopee-revisar-anuncios-no-comeco-do-ano','Passo a passo Shopee','Revise seus ^anúncios^ no começo do ano','Uma hora de ajustes',
 [('Veja os que mais vendem','Reveja foto, título e descrição dos seus campeões.'),
  ('Atualize o que mudou','Preço, estoque e prazo de postagem precisam estar corretos.'),
  ('Teste uma mudança','Mude um ponto por vez e compare os números.')],
 'Como revisar os anúncios da Shopee no começo do ano em 3 passos: campeões, dados atualizados e um teste. Salve.','Salve e ^revise^','E me conta o que você vai ajustar.'))
add(D,'1400',ia('ia-revisao-de-anuncios-antigos','Revisão de ^anúncios^ antigos com IA','Sem inventar característica',
 [('Escolha um anúncio','Comece pelo que tem mais visitas e poucas vendas.'),
  ('Use este prompt','Revise este título e esta descrição de produto para ficarem mais claros, mantendo só as informações que eu forneci. Sugira 2 versões.'),
  ('Confira os fatos','Garanta que material, medida e uso estão corretos antes de publicar.')],
 'Como usar IA para revisar anúncios antigos, sem inventar característica, em 3 passos. Comente PROMPT.'))
add(D,'1900',J('mito-so-comeco-em-janeiro',[
 {'k':'Mito ou verdade','t':'"Só começo em ^janeiro^"','b':'Será que precisa esperar?'},
 {'k':'O que pesa','t':'Um começo pequeno *já conta*','b':'Dá para fazer uma lista, gravar um vídeo ou testar uma live curta antes do ano virar.'},
 {'k':'Na prática','t':'Escolha *uma* ação','b':'Algo que caiba em 30 minutos e que você consiga repetir.'},
 {'k':'Atenção','t':'Resultado *varia*','b':'Começar cedo não garante venda. Meça e ajuste.'},
 end('Qual é a sua ^primeira ação^?','Comente aqui embaixo.')],
 'Mito: só começo em janeiro. Um começo pequeno já conta: escolha uma ação de 30 minutos e repita. Comente a sua primeira ação.'))
add(D,'2100',lst('ultimo-planejamento-do-ano','Para refletir','O último ^planejamento^ do ano',
 ['Agradeça a quem te ajudou','Escolha uma meta pequena','Marque a primeira ação de janeiro'],
 'O último planejamento do ano: agradecer, escolher uma meta pequena e marcar a primeira ação de janeiro. Qual é a sua?','Qual é a ^sua^?','Conte nos comentários.'))

for j in jobs:
    for s in j['slides']:
        if s.get('b')=='':s.pop('b')
json.dump(jobs,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(jobs),sum(len(j['slides']) for j in jobs))
