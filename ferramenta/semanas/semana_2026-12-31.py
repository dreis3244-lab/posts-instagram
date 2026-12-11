import json,sys
# Semana 31/12/2026 a 06/01/2027 (35 carrosseis, 5 por dia: 08h, 11h, 14h, 19h, 21h)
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


# ===================== QUI 31/12 =====================
D='2026-12-31'
S='Fonte: Mercado&Consumo (04/12/2026)'
add(D,'0800',news('novidade-tiktok-shop-520-por-cento-black-friday','Novidade: TikTok Shop','TikTok Shop: ^+520%^ nas vendas diárias na Black Friday','Dado da Social Digital Commerce, que opera marcas na plataforma',
 [('+520%','Vendas médias diárias no TikTok Shop na Black Friday 2026, segundo a empresa'),('+324%','Faturamento médio diário da operação da empresa, de 22 a 30/11, sobre a última semana de outubro'),('9 dias','Concentraram 50% do faturamento do mês')],S,
 ('Dado de *uma empresa*','São números internos da Social Digital Commerce, sem amostra e sem valores em reais. A base exata do 520% não é informada.'),
 ('Datas *concentram* vendas','Planeje estoque e lives para os dias de pico e compare com os seus próprios números.'),
 'A Social Digital Commerce diz que as vendas médias diárias no TikTok Shop subiram 520% na Black Friday de 2026 e que 9 dias concentraram 50% do faturamento do mês. Dados internos da empresa, sem amostra informada. Fonte: Mercado&Consumo (04/12/2026). Comente LIVE.'))
add(D,'1100',steps('tiktok-video-balanco-do-ano','Passo a passo de vídeo','Vídeo de ^balanço do ano^ em 15 segundos','Para fechar 2026 com os seus clientes',
 [('Escolha três momentos','Uma venda, uma live e um aprendizado. Três cenas curtas bastam.'),
  ('Mostre com imagens reais','Use fotos e vídeos seus. Não precisa de edição complicada.'),
  ('Termine com um convite','Agradeça e diga o que você vai trazer em janeiro.')],
 'Como gravar um vídeo de balanço do ano em 3 passos: três momentos, imagens reais e um convite. Salve.','Salve e ^grave^ o seu','E me conta qual foi o seu melhor momento de 2026.'))
add(D,'1400',ia('ia-resumir-comentarios-dos-clientes','Resumo dos ^comentários^ dos clientes com IA','Para descobrir o que as pessoas mais perguntam',
 [('Copie os comentários','Junte perguntas e elogios do ano. Tire nomes e dados pessoais.'),
  ('Use este prompt','Leia estes comentários de clientes e liste as 5 dúvidas mais comuns, os 3 elogios mais citados e 1 melhoria sugerida. Não invente nada.'),
  ('Confira por amostra','Releia alguns comentários e veja se o resumo bate com o que foi dito.')],
 'Como usar IA para resumir os comentários dos clientes e achar as dúvidas mais comuns, em 3 passos. Tire dados pessoais antes. Comente PROMPT.'))
add(D,'1900',J('mito-preciso-aparecer-todo-dia',[
 {'k':'Mito ou verdade','t':'"Preciso aparecer ^todo dia^"','b':'Será que a regra é essa?'},
 {'k':'O que pesa','t':'*Ritmo* que você consegue manter','b':'Postar todo dia pode funcionar para uns e pesar para outros. Um ritmo possível costuma durar mais.'},
 {'k':'Na prática','t':'Escolha *dias fixos*','b':'Defina quantos dias por semana cabem na sua rotina e cumpra por um mês.'},
 {'k':'Atenção','t':'Resultado *varia*','b':'Não há frequência mágica. Meça o que dá retorno para o seu perfil.'},
 end('Qual é o seu ^ritmo^?','Comente aqui embaixo.')],
 'Mito: preciso aparecer todo dia. Um ritmo que você consegue manter pode valer mais. Escolha dias fixos e meça. Qual é o seu ritmo?'))
add(D,'2100',lst('virada-o-que-levar-e-o-que-deixar','Para refletir','Na virada: o que ^levar^ e o que deixar',
 ['Levar o que funcionou','Deixar o que cansou','Escolher uma coisa nova para testar'],
 'Na virada do ano, escolha o que levar, o que deixar e uma coisa nova para testar. Qual é a sua?','Qual é a ^sua^?','Conte nos comentários e feliz 2027.'))

# ===================== SEX 01/01 =====================
D='2027-01-01'
S='Fonte: Olhar Digital (10/12/2026)'
add(D,'0800',news('novidade-instagram-novidades-para-lives','Novidade: Instagram','Instagram lança ^novidades^ para lives no Brasil','Pacote anunciado em 10/12',
 [('Reels','Lives podem aparecer na aba Reels para quem não segue o criador'),('Presentes','Espectadores enviam presentes comprados com Estrelas'),('Afiliados','Links de afiliados nas lives, com possível comissão')],S,
 ('Liberação *gradual*','Os recursos vão para contas elegíveis e a disponibilidade pode variar. A matéria não traz critérios nem datas.'),
 ('Live *ganha espaço*','Se você faz live, prepare título, produto e roteiro. Confira no seu app o que já está disponível.'),
 'O Instagram lançou um pacote com mais de dez novidades para lives no Brasil, entre elas lives na aba Reels, presentes com Estrelas e links de afiliados. A liberação é para contas elegíveis e pode variar. Fonte: Olhar Digital (10/12/2026). Comente LIVE.'))
add(D,'1100',steps('instagram-preparar-a-primeira-live-do-ano','Passo a passo Instagram','Prepare a ^primeira live^ do ano','Simples e sem pressa',
 [('Escolha um tema só','Um produto ou uma dúvida. Quem chega depois entende rápido.'),
  ('Anote três pontos','Escreva o que mostrar, o que responder e como encerrar.'),
  ('Confira o seu app','Veja quais recursos de live já estão disponíveis na sua conta.')],
 'Como preparar a primeira live do ano no Instagram em 3 passos: um tema, três pontos e conferir os recursos do seu app. Salve.','Salve e ^prepare^ a sua','E me conta quando você vai ao ar.'))
add(D,'1400',ia('ia-metas-realistas-para-janeiro','Metas ^realistas^ de janeiro com IA','Pequenas e possíveis de cumprir',
 [('Liste o ponto de partida','Quantas vendas, lives e posts você faz hoje. Use só números seus.'),
  ('Use este prompt','Com base nestes números, sugira 3 metas pequenas e realistas para janeiro, com uma ação por semana. Não prometa resultado.'),
  ('Escolha uma meta','Fique com a que cabe na sua rotina e acompanhe toda semana.')],
 'Como usar IA para definir metas realistas para janeiro em 3 passos, sem promessa de resultado. Comente PROMPT.'))
add(D,'1900',enq('enquete-tempo-por-dia-para-vender','Quanto tempo por dia você dedica à loja?',['Menos de 1 hora','De 1 a 2 horas','De 3 a 4 horas','Mais de 4 horas'],
 'Enquete: quanto tempo por dia você dedica à sua loja? Comente a letra: A menos de 1 hora, B de 1 a 2 horas, C de 3 a 4 horas ou D mais de 4 horas.'))
add(D,'2100',lst('primeiro-dia-do-ano-um-passo','Para refletir','Primeiro dia do ano: um ^passo^ basta',
 ['Respire e agradeça','Escolha uma ação pequena','Faça hoje, sem cobrar perfeição'],
 'Primeiro dia do ano: respire, escolha uma ação pequena e faça hoje. Qual é a sua?','Qual é a ^sua^ ação?','Conte nos comentários.'))

# ===================== SAB 02/01 =====================
D='2027-01-02'
S='Fonte: Exame (27/11/2026)'
add(D,'0800',news('novidade-mercado-livre-black-friday-27x-e-entrega-1h','Novidade: Mercado Livre','Mercado Livre: Black Friday com ^27x^ sem juros','Balanço divulgado pela própria empresa em 27/11',
 [('54 mi','Produtos com desconto, 160% a mais que em 2025'),('27x','Parcelamento sem juros no cartão Mercado Pago, inédito na edição'),('1 hora','Entrega Envios Agora, em estreia na Grande São Paulo')],S,
 ('Dados da *empresa*','Balanço parcial, da meia-noite ao meio-dia de 27/11. A matéria não traz valores absolutos de vendas e não é auditoria independente.'),
 ('Parcela e prazo *pesam*','O cliente compara parcela e entrega. Deixe prazo e condições claros no seu anúncio.'),
 'O Mercado Livre diz ter tido recordes na Black Friday de 2026, com 54 milhões de produtos com desconto, parcelamento em 27x sem juros no cartão Mercado Pago e entrega em até 1 hora na Grande São Paulo. Balanço parcial da empresa, até o meio-dia. Fonte: Exame (27/11/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('shopee-conferir-pedidos-e-prazos-na-volta','Passo a passo Shopee','Pedidos e prazos: ^confira^ na volta','Antes de abrir a loja de novo',
 [('Veja os pedidos em aberto','Abra a lista e separe o que precisa ser enviado primeiro.'),
  ('Confira prazo e estoque','Veja se o prazo de postagem e as quantidades dos anúncios estão corretos.'),
  ('Responda as mensagens','Comece pelas dúvidas mais antigas e use o chat da plataforma.')],
 'Como retomar a loja da Shopee depois das festas em 3 passos: pedidos, prazos e mensagens. Confira as regras atuais da plataforma. Salve.','Salve e ^confira^ a sua','E me conta o que você vai olhar primeiro.'))
add(D,'1400',ia('ia-modelo-de-resposta-sobre-disponibilidade','Resposta sobre ^disponibilidade^ com IA','Clara e sem prometer o que não confirmou',
 [('Confirme o estoque','Olhe o estoque real antes de responder.'),
  ('Use este prompt','Escreva uma resposta curta e educada para um cliente que pergunta se o produto está disponível. Use só estas informações: [cole aqui]. Não prometa prazo.'),
  ('Revise e envie','Confira se a resposta bate com o seu estoque e envie pelo canal da plataforma.')],
 'Como usar IA para responder sobre disponibilidade do produto sem prometer o que não confirmou, em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-ticket-medio','O que é ^ticket médio^?','Um número para olhar todo mês.',
 ['O valor médio de cada pedido','O preço do frete','O número de visitas','Uma taxa da plataforma'],'É a *letra A*','Ticket médio é o valor médio gasto por pedido: faturamento dividido pelo número de pedidos.',
 'Use para *comparar*','Compare mês a mês. Combos e kits honestos podem ajudar a aumentar o valor do pedido.',
 'Quiz: o que é ticket médio? Resposta: A, o valor médio de cada pedido. Comente a letra que você marcou.'))
add(D,'2100',lst('aprender-com-um-erro','Para refletir','Aprender com um ^erro^ de 2026',
 ['Escreva o que aconteceu','Anote o que você faria diferente','Transforme em uma regra para 2027'],
 'Aprender com um erro de 2026: escreva o que aconteceu, o que faria diferente e transforme em uma regra. Qual foi o seu aprendizado?','Qual foi o ^seu^?','Conte nos comentários.'))

# ===================== DOM 03/01 =====================
D='2027-01-03'
S='Fonte: Mundo do Marketing (02/12/2026)'
add(D,'0800',news('novidade-cielo-cyber-monday-ecommerce-20-por-cento','Novidade: Cyber Monday','Cyber Monday: e-commerce cresceu ^20,1%^','Índice Cielo do Varejo Ampliado (ICVA)',
 [('+20,1%','E-commerce na Cyber Monday (30/11), sobre a mesma data de 2025'),('+21,4%','E-commerce na Black Friday (27/11)'),('-2,8%','Varejo físico na Cyber Monday, e -5,8% na Black Friday')],S,
 ('Índice da *Cielo*','A matéria não descreve a metodologia do ICVA. A comparação é com a mesma data de 2025.'),
 ('Online *segue em alta*','O canal digital cresceu mais que o físico nessas datas, mas o resultado de cada loja depende de produto e execução.'),
 'Segundo o Índice Cielo do Varejo Ampliado, o e-commerce cresceu 20,1% na Cyber Monday (30/11) e 21,4% na Black Friday, enquanto o varejo físico recuou 2,8% e 5,8%. Comparação com as mesmas datas de 2025. Fonte: Mundo do Marketing (02/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('live-abrir-com-gancho-em-10-segundos','Passo a passo de live','Abra a live com um ^gancho^ de 10 segundos','Para quem chega no meio entender o assunto',
 [('Diga o que vai mostrar','Uma frase curta: "Hoje eu mostro este produto e respondo as suas dúvidas".'),
  ('Mostre o produto logo','Já nos primeiros segundos, deixe o item na tela.'),
  ('Repita de tempos em tempos','Quem entra depois precisa ouvir de novo o tema e como comprar.')],
 'Como abrir a live com um gancho de 10 segundos em 3 passos: dizer o que vai mostrar, mostrar o produto e repetir. Salve.','Salve e ^treine^','E me conta qual será o seu gancho.'))
add(D,'1400',ia('ia-ideias-de-live-para-janeiro','Ideias de ^live^ para janeiro com IA','Quatro lives, uma ideia por vez',
 [('Diga o que você vende','Descreva o produto e quem costuma comprar.'),
  ('Use este prompt','Sugira 4 temas de live curta para janeiro para uma loja pequena que vende [seu produto], cada um com um objetivo simples. Sem promessas de resultado.'),
  ('Escolha uma','Fique com a mais fácil de gravar e coloque na agenda.')],
 'Como usar IA para ter 4 ideias de live para janeiro em 3 passos. Comente PROMPT.'))
add(D,'1900',enq('enquete-plataforma-que-voce-usa-hoje','Em qual plataforma você mais vende hoje?',['TikTok Shop','Shopee','Instagram','Outra ou ainda não vendo'],
 'Enquete: em qual plataforma você mais vende hoje? Comente a letra: A TikTok Shop, B Shopee, C Instagram ou D outra ou ainda não vendo.'))
add(D,'2100',J('resumo-da-semana-31-12-a-03-01',[
 {'k':'Resumo da semana','t':'^31/12 a 03/01^ em poucos pontos','b':'O que vimos e o que fazer'},
 {'l':'list','k':'Novidades','t':'O que *saiu* nas notícias','items':[{'a':'TikTok Shop','t':'Social Digital Commerce diz +520% nas vendas diárias na Black Friday'},{'a':'Instagram','t':'Novidades para lives no Brasil'},{'a':'Mercado Livre','t':'Black Friday com 27x sem juros, segundo a empresa'},{'a':'Cyber Monday','t':'E-commerce +20,1%, segundo a Cielo'}]},
 {'k':'Para a nova semana','t':'*Um passo* para cada novidade','b':'Planeje os dias de pico, prepare uma live, deixe parcela e prazo claros e acompanhe os seus números.'},
 end('Salve e ^envie^ para um amigo','Quem vende online precisa ver isso.')],
 'Resumo da semana: TikTok Shop, Instagram, Mercado Livre e Cyber Monday. Salve e envie para um amigo que vende online.'))

# ===================== SEG 04/01 =====================
D='2027-01-04'
S='Fonte: Central do Varejo (07/12/2026)'
add(D,'0800',news('novidade-neotrust-black-friday-abaixo-da-projecao','Novidade: Black Friday 2026','Black Friday ficou ^abaixo^ da projeção','Números da Neotrust citados pela Central do Varejo',
 [('R$ 11,66 bi','E-commerce de 26 a 29/11, alta de 4,4%'),('R$ 13,3 bi','Projeção da Neotrust, com resultado 12,3% abaixo'),('R$ 3,79 bi','No 11.11, alta de 44,6% e acima da projeção de R$ 3,17 bi')],S,
 ('Fonte *secundária*','Os números da Neotrust aparecem citados na matéria, sem metodologia na página. A Confi falou em antecipação das promoções.'),
 ('Datas *se espalham*','Parte da demanda foi para antes da sexta. Distribuir ofertas ao longo do mês pode ajudar a não depender de um dia só.'),
 'Segundo números da Neotrust citados pela Central do Varejo, o e-commerce movimentou R$ 11,66 bi de 26 a 29/11 (alta de 4,4%), 12,3% abaixo da projeção de R$ 13,3 bi. O 11.11 somou R$ 3,79 bi (alta de 44,6%). Fonte: Central do Varejo (07/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('tiktok-organizar-a-vitrine-de-produtos','Passo a passo TikTok Shop','Organize a ^vitrine^ da sua loja','Para o cliente achar o produto rápido',
 [('Destaque os campeões','Coloque no topo os produtos que mais saem.'),
  ('Revise títulos e fotos','Títulos claros e fotos nítidas ajudam o cliente a entender o item.'),
  ('Confira preço e estoque','Atualize o que mudou e tire do ar o que acabou.')],
 'Como organizar a vitrine da sua loja no TikTok Shop em 3 passos: campeões no topo, títulos e fotos revisados, preço e estoque conferidos. Confira as regras atuais. Salve.','Salve e ^revise^','E me conta o que você vai mudar.'))
add(D,'1400',ia('ia-checklist-da-primeira-semana-do-ano','Checklist da ^primeira semana^ com IA','Volte com a loja organizada',
 [('Liste as áreas','Pedidos, mensagens, anúncios, estoque e conteúdo.'),
  ('Use este prompt','Monte um checklist para a primeira semana de janeiro de uma loja online, dividido por dia, com tarefas curtas.'),
  ('Ajuste à sua rotina','Tire o que não serve e comece pela tarefa mais fácil.')],
 'Como usar IA para montar o checklist da primeira semana do ano da sua loja em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-conversao','O que é ^conversão^?','Um conceito que ajuda a entender os números.',
 ['Trocar de moeda','A parte dos visitantes que compra','O prazo de entrega','Um tipo de cupom'],'É a *letra B*','Conversão é a parte das pessoas que visitam o seu anúncio ou a sua live e acabam comprando.',
 'Use para *melhorar*','Se muita gente vê e pouca compra, revise foto, preço e descrição.',
 'Quiz: o que é conversão? Resposta: B, a parte dos visitantes que compra. Comente a letra que você marcou.'))
add(D,'2100',J('plano-da-semana-04-a-10-01',[
 {'k':'Plano da semana','t':'^04 a 10/01^ em 3 prioridades','b':'Para começar o ano com foco'},
 {'l':'list','k':'Prioridades','t':'O que *fazer* nos próximos dias','items':[{'a':'1','t':'Organizar pedidos, mensagens e estoque'},{'a':'2','t':'Gravar uma live ou um vídeo curto'},{'a':'3','t':'Anotar os números da semana'}]},
 {'k':'Dica','t':'*Pouco*, mas toda semana','b':'Prefira prioridades pequenas e possíveis de cumprir.'},
 end('Qual é a sua ^prioridade^?','Conte nos comentários.')],
 'Plano da semana de 04 a 10/01: organizar a loja, gravar uma live ou vídeo e anotar os números. Qual é a sua prioridade?'))

# ===================== TER 05/01 =====================
D='2027-01-05'
S='Fonte: Consumidor Moderno (04/12/2026)'
add(D,'0800',news('novidade-lwsa-cartao-e-pix-quase-empatados','Novidade: Pagamentos','Black Friday: ^cartão e Pix^ quase empatados','Levantamento da LWSA, com dados de Tray e Vindi',
 [('48,4%','Dos pedidos pagos nas lojas virtuais da Tray foram no cartão'),('47%','Foram no Pix'),('+45,5%','Valor no Bolepix, na Vindi; o boleto tradicional caiu 19,3%')],S,
 ('Base *da LWSA*','Os dados vêm de lojistas das plataformas do grupo. A matéria não informa amostra nem metodologia.'),
 ('Deixe o pagamento *claro*','Informe as formas de pagamento antes de o cliente perguntar. Isso ajuda a evitar dúvidas.'),
 'Em levantamento da LWSA, 48,4% dos pedidos pagos nas lojas virtuais da Tray na Black Friday foram no cartão e 47% no Pix. Na Vindi, o Bolepix cresceu 45,5% em valor e o boleto tradicional caiu 19,3%. Fonte: Consumidor Moderno (04/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('live-explicar-formas-de-pagamento','Passo a passo de live','Explique as ^formas de pagamento^ na live','Menos dúvida no chat',
 [('Fale logo no começo','Diga como o cliente paga e onde clicar para comprar.'),
  ('Mostre na tela','Se possível, mostre o caminho da compra na plataforma.'),
  ('Repita ao fim','Quem chegou depois ouve de novo antes de encerrar.')],
 'Como explicar as formas de pagamento na live em 3 passos: falar no começo, mostrar na tela e repetir no fim. Confira as regras atuais da plataforma. Salve.','Salve e ^use^ na sua live','E me conta a dúvida de pagamento mais comum.'))
add(D,'1400',ia('ia-perguntas-frequentes-do-produto','Perguntas ^frequentes^ do produto com IA','Para responder mais rápido',
 [('Reúna as dúvidas','Anote o que os clientes mais perguntam sobre o produto.'),
  ('Use este prompt','Com estas dúvidas e estas informações do produto, escreva 5 perguntas e respostas curtas. Use só o que eu informei e não invente característica.'),
  ('Confira os fatos','Revise medida, material e prazo antes de publicar.')],
 'Como usar IA para criar perguntas frequentes do produto em 3 passos, sem inventar característica. Comente PROMPT.'))
add(D,'1900',J('mito-live-so-funciona-com-desconto',[
 {'k':'Mito ou verdade','t':'"Live só funciona com ^desconto^"','b':'Vamos olhar com calma'},
 {'k':'O que pesa','t':'*Confiança* também decide','b':'Mostrar o produto em uso e responder dúvidas pode ajudar o cliente a decidir. O que pesa varia por produto.'},
 {'k':'Na prática','t':'*Teste* sem mexer no preço','b':'Faça uma live focada em mostrar e explicar, e compare com uma live de oferta.'},
 {'k':'Atenção','t':'Resultado *varia*','b':'Não há garantia de venda. Meça e decida com os seus dados.'},
 end('O que você ^testaria^?','Comente aqui embaixo.')],
 'Mito: live só funciona com desconto. Mostrar o produto e responder dúvidas também pode ajudar. Teste e compare com os seus números. O que você testaria?'))
add(D,'2100',lst('anotar-uma-vitoria-da-semana','Para refletir','Anote uma ^vitória^ da semana',
 ['Uma mensagem respondida com cuidado','Um anúncio melhorado','Uma live ou vídeo que saiu do papel'],
 'Anote uma vitória da semana: uma mensagem bem respondida, um anúncio melhorado, um vídeo que saiu do papel. Qual foi a sua?','Qual foi a ^sua^?','Conte nos comentários.'))

# ===================== QUA 06/01 =====================
D='2027-01-06'
S='Fonte: Consumidor Moderno (04/12/2026)'
add(D,'0800',news('novidade-lwsa-social-commerce-11-por-cento','Novidade: Social commerce','Social commerce: de ^2,4%^ para quase 11% dos pedidos','Black Friday entre lojistas que usam o Bling',
 [('~11%','Dos pedidos da Black Friday vieram de canais de venda pelas redes, contra 2,4% em 2025'),('+346,9%','Vendas pelo TikTok Shop na base do Bling'),('+106,8%','Vendas pelo TikTok Shop na base da Tray')],S,
 ('Base de *lojistas*','Dados da LWSA, só de lojistas das suas plataformas. Não é o mercado inteiro, e a matéria não informa a amostra.'),
 ('Rede social *vira vitrine*','Vale testar vídeo e live com o seu produto e medir, sem esperar resultado garantido.'),
 'Em levantamento da LWSA, canais de venda pelas redes sociais chegaram a quase 11% dos pedidos da Black Friday entre lojistas do Bling, contra 2,4% em 2025. Vendas pelo TikTok Shop subiram 346,9% no Bling e 106,8% na Tray. Fonte: Consumidor Moderno (04/12/2026). Comente LIVE.'))
add(D,'1100',steps('shopee-fotos-claras-do-produto','Passo a passo Shopee','Fotos ^claras^ para o seu anúncio','Sem equipamento caro',
 [('Use luz natural','Perto de uma janela, sem sombra forte sobre o produto.'),
  ('Fundo limpo','Um fundo simples faz o produto aparecer.'),
  ('Mostre tamanho e detalhe','Inclua uma foto com algo para comparar tamanho e uma de perto.')],
 'Como tirar fotos claras do produto para anúncios na Shopee em 3 passos: luz natural, fundo limpo e tamanho e detalhe. Confira as regras de imagem da plataforma. Salve.','Salve e ^teste^','E me conta qual foto você vai refazer.'))
add(D,'1400',ia('ia-roteiro-de-video-de-30-segundos','Roteiro de vídeo de ^30 segundos^ com IA','Curto, claro e seu',
 [('Defina o produto','Escolha um item e o principal motivo de alguém querer ele.'),
  ('Use este prompt','Crie um roteiro de vídeo de 30 segundos sobre [produto], com gancho, demonstração e convite final. Use só informações que eu forneci e não prometa resultado.'),
  ('Grave do seu jeito','Adapte as palavras para a sua fala e confira os fatos.')],
 'Como usar IA para criar o roteiro de um vídeo de 30 segundos do seu produto em 3 passos. Comente PROMPT.'))
add(D,'1900',enq('enquete-conteudo-que-voce-quer-em-janeiro','Que conteúdo você quer ver em janeiro?',['Passo a passo de live','IA com prompts','Notícias do mercado','Quizzes e enquetes'],
 'Enquete: que conteúdo você quer ver em janeiro? Comente a letra: A passo a passo de live, B IA com prompts, C notícias do mercado ou D quizzes e enquetes.'))
add(D,'2100',lst('um-mes-uma-prioridade','Para refletir','Um mês, uma ^prioridade^',
 ['Escolha a prioridade do mês','Divida em quatro ações semanais','Revise no último dia'],
 'Um mês, uma prioridade: escolha uma, divida em quatro ações semanais e revise no último dia. Qual é a sua?','Qual é a ^sua^?','Conte nos comentários.'))

for j in jobs:
    for s in j['slides']:
        if s.get('b')=='':s.pop('b')
json.dump(jobs,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(jobs),sum(len(j['slides']) for j in jobs))
