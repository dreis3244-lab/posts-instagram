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


def ianews(j):
    j['cap']=j['cap'].replace(HT,HIA);return j

# ===================== QUI 07/01 =====================
D='2027-01-07'
S='Fonte: Central do Varejo (15/12/2026)'
add(D,'0800',news('novidade-abiacom-natal-33-bilhoes','Novidade: Natal 2026','E-commerce no Natal: ^R$ 33,34 bi^ projetados','Projeção da Abiacom para 23/11 a 25/12',
 [('R$ 33,34 bi','Faturamento projetado, alta de 24,3% sobre 2025 (R$ 26,82 bi)'),('+31,1%','Pedidos: de 38,27 mi para 50,19 mi'),('R$ 664,30','Ticket médio estimado, queda de 5,2% sobre R$ 700,70')],S,
 ('É *projeção*','Estimativa da Abiacom para o período de 23/11 a 25/12, que inclui a Black Friday. Não é resultado fechado.'),
 ('Mais pedidos, *ticket menor*','Com ticket menor, olhe a margem de cada venda antes de baixar preço.'),
 'A Abiacom projeta que o e-commerce brasileiro fature R$ 33,34 bi no Natal de 2026 (23/11 a 25/12), alta de 24,3%, com mais pedidos e ticket médio estimado menor (R$ 664,30). É projeção, não resultado fechado. Fonte: Central do Varejo (15/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('live-mostrar-o-produto-em-3-angulos','Passo a passo de live','Mostre o produto em ^3 ângulos^','Para o cliente entender sem perguntar',
 [('De perto','Mostre detalhe, textura e acabamento com boa luz.'),
  ('Em uso','Mostre o produto funcionando ou sendo usado.'),
  ('Com tamanho','Compare com um objeto comum ou mostre a medida real.')],
 'Como mostrar o produto na live em 3 ângulos: de perto, em uso e com tamanho. Salve e teste na próxima.','Salve e ^teste^ na live','E me conta qual ângulo faltava.'))
add(D,'1400',ia('ia-roteiro-de-unboxing','Roteiro de ^unboxing^ com IA','Para mostrar o produto chegando',
 [('Descreva a embalagem','Conte o que vem na caixa e o que você quer destacar.'),
  ('Use este prompt','Crie um roteiro de 30 segundos de unboxing deste produto, com abertura, 3 detalhes para mostrar e uma frase final. Não invente característica.'),
  ('Grave com o produto real','Confira se tudo o que o roteiro diz aparece no produto.')],
 'Como usar IA para criar um roteiro de unboxing em 3 passos, sem inventar característica. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-custo-fixo','O que é ^custo fixo^?','Uma conta que entra no seu preço.',
 ['O custo que muda a cada venda','O gasto que existe mesmo sem vender','O valor do frete','O desconto da oferta'],'É a *letra B*','Custo fixo é o gasto que você tem todo mês, venda ou não, como internet, ferramentas e assinaturas.',
 'Conte no *preço*','Some os custos fixos e os variáveis para saber quanto sobra de cada venda.',
 'Quiz: o que é custo fixo? Resposta: B, o gasto que existe mesmo sem vender. Comente a letra que você marcou.'))
add(D,'2100',lst('so-o-proximo-passo-importa','Para refletir','Só o ^próximo passo^ importa',['Escolha uma tarefa pequena','Faça agora, em 15 minutos','Anote que está feito'],
 'Só o próximo passo importa: escolha uma tarefa pequena, faça em 15 minutos e anote que está feito. Qual é a sua?','Qual é a ^sua^ tarefa?','Conte nos comentários.'))

# ===================== SEX 08/01 =====================
D='2027-01-08'
S='Fonte: BPMoney (15/12/2026)'
add(D,'0800',ianews(news('novidade-nuvemshop-agentes-de-ia-50-milhoes','Novidade: IA nas vendas','Nuvemshop: ^R$ 50 mi^ em compras por agentes de IA','Dado divulgado pela própria plataforma',
 [('R$ 50 mi','Compras originadas por agentes de IA na Nuvemshop em 2026'),('8,1x','Pedidos vindos de assistentes de IA no 1º semestre, sobre 2025'),('7 mil+','Lojas com conversões vindas de IA')],S,
 ('Dado da *empresa*','Os números são da Nuvemshop e a matéria não informa metodologia. O valor é pequeno diante do e-commerce total.'),
 ('Descreva *bem* o produto','Informações claras e corretas ajudam o cliente, e as ferramentas de IA, a entender o seu item.'),
 'A Nuvemshop diz que compras originadas por agentes de IA somaram R$ 50 milhões em 2026 e que, no 1º semestre, pedidos vindos de assistentes de IA subiram 8,1 vezes sobre 2025. Dados da própria empresa, sem metodologia informada. Fonte: BPMoney (15/12/2026). Comente PROMPT.',cta='PROMPT',et='Quer ^prompts^ de IA para vender?')))
add(D,'1100',steps('tiktok-escolher-o-produto-da-semana','Passo a passo TikTok Shop','Escolha o ^produto da semana^','Foco em um item por vez',
 [('Olhe os seus números','Veja qual produto teve mais cliques, perguntas ou vendas.'),
  ('Confira margem e estoque','Só destaque o que você consegue entregar com lucro.'),
  ('Crie 3 conteúdos','Um vídeo, um post e uma live mostrando o mesmo produto.')],
 'Como escolher o produto da semana no TikTok Shop em 3 passos: números, margem e estoque, e três conteúdos. Confira as regras atuais. Salve.','Salve e ^escolha^ o seu','E me conta qual é o produto desta semana.'))
add(D,'1400',ia('ia-perguntas-para-o-fornecedor','Perguntas para o ^fornecedor^ com IA','Antes de comprar um lote',
 [('Diga o produto','Informe o item, a quantidade e o prazo que você precisa.'),
  ('Use este prompt','Liste 10 perguntas que devo fazer a um fornecedor antes de comprar este produto: qualidade, prazo, troca, nota fiscal e embalagem.'),
  ('Peça por escrito','Guarde as respostas e compare com outro fornecedor.')],
 'Como usar IA para montar perguntas para o fornecedor antes de comprar um lote, em 3 passos. Comente PROMPT.'))
add(D,'1900',J('mito-preciso-investir-muito-para-comecar',[
 {'k':'Mito ou verdade','t':'"Preciso investir ^muito^ para começar"','b':'Vamos olhar com calma'},
 {'k':'O que pesa','t':'Comece *pequeno* e meça','b':'Muita gente começa com poucos produtos e um celular. O que cabe no seu bolso varia.'},
 {'k':'Na prática','t':'Defina um *limite*','b':'Escolha um valor que você aceita perder e teste com poucos itens antes de ampliar.'},
 {'k':'Atenção','t':'Todo negócio tem *risco*','b':'Não há garantia de retorno. Conte custos, taxas e frete antes de comprar estoque.'},
 end('Qual é o seu ^limite^?','Comente aqui embaixo.')],
 'Mito: preciso investir muito para começar. Muita gente começa pequeno e mede, mas todo negócio tem risco. Defina um limite e conte os custos. Qual é o seu limite?'))
add(D,'2100',lst('tres-perguntas-antes-de-postar','Para refletir','3 perguntas antes de ^postar^',
 ['Para quem é este post?','Qual é a ação que eu quero?','Tem algum dado que eu preciso conferir?'],
 'Três perguntas antes de postar: para quem é o post, qual ação você quer e se há dado para conferir. Qual você costuma esquecer?','Qual você ^esquece^?','Conte nos comentários.'))

# ===================== SAB 09/01 =====================
D='2027-01-09'
S='Fonte: Nortão MT (17/12/2026)'
add(D,'0800',news('novidade-mercado-livre-frete-e-nota-fiscal-2027','Novidade: Mercado Livre','Mercado Livre avisa: ^frete^ e nota fiscal em 2027','Orientação aos vendedores, segundo a matéria',
 [('01/01/2027','Início das mudanças ligadas à reforma tributária'),('Frete','Pode entrar na base de IBS e CBS quando a entrega é feita ou contratada pelo vendedor e cobrada na venda'),('Fim de dez.','Prazo orientado para ajustar a emissão de notas')],S,
 ('Atenção ao *detalhe*','A matéria cita o art. 12 da LC 214/2025 e diz que o sistema vai comparar a nota com o valor pago; divergência pode barrar o envio, conforme a modalidade.'),
 ('Fale com seu *contador*','Cada caso é diferente. Confirme com o seu contador e no comunicado oficial da plataforma.'),
 'Segundo o Nortão MT, o Mercado Livre começou a orientar vendedores sobre mudanças fiscais a partir de 01/01/2027, e o frete pode entrar no cálculo dos tributos em algumas situações. Não é orientação contábil: fale com o seu contador e confira o comunicado oficial. Fonte: Nortão MT (17/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('shopee-revisar-titulos-dos-anuncios','Passo a passo Shopee','Revise os ^títulos^ dos seus anúncios','Para o cliente achar e entender',
 [('Comece pelo produto','Coloque o nome do item nas primeiras palavras.'),
  ('Inclua o essencial','Tamanho, cor, material ou quantidade, só o que for verdade.'),
  ('Evite exagero','Não use palavras que prometem o que o produto não faz.')],
 'Como revisar os títulos dos anúncios na Shopee em 3 passos: nome primeiro, informação essencial e sem exagero. Confira as regras atuais da plataforma. Salve.','Salve e ^revise^ um hoje','E me conta qual título você vai melhorar.'))
add(D,'1400',ia('ia-resposta-para-pedido-de-rastreio','Resposta sobre ^rastreio^ com IA','Clara e sem prometer prazo',
 [('Reúna os dados reais','Pegue o status do pedido na plataforma antes de responder.'),
  ('Use este prompt','Escreva uma resposta curta e educada para um cliente que pergunta onde está o pedido. Use só este status: [cole aqui]. Não prometa data.'),
  ('Revise e envie','Confira o status e envie pelo canal da plataforma.')],
 'Como usar IA para responder pedidos de rastreio sem prometer prazo, em 3 passos. Comente PROMPT.'))
add(D,'1900',enq('enquete-qual-tipo-de-live-voce-prefere','Qual tipo de live você prefere assistir?',['Demonstração de produto','Perguntas e respostas','Passo a passo','Bastidores da loja'],
 'Enquete: qual tipo de live você prefere assistir? Comente a letra: A demonstração de produto, B perguntas e respostas, C passo a passo ou D bastidores da loja.'))
add(D,'2100',lst('descanse-e-volte-com-foco','Para refletir','Descanse e volte com ^foco^',
 ['Escolha um horário para desligar','Separe o fim de semana do trabalho','Na segunda, comece pela tarefa mais fácil'],
 'Descanse e volte com foco: horário para desligar, fim de semana separado do trabalho e uma tarefa fácil na segunda. Qual você vai fazer?','Qual você ^vai fazer^?','Conte nos comentários.'))

# ===================== DOM 10/01 =====================
D='2027-01-10'
S='Fonte: Capital Aberto (25/11/2026)'
add(D,'0800',news('novidade-ebanx-pix-200-bilhoes-2027','Novidade: Pagamentos','Pix deve passar de ^US$ 200 bi^ no e-commerce em 2027','Projeção do EBANX, publicada em 25/11',
 [('US$ 203,4 bi','Pix no e-commerce brasileiro em 2027, alta de 15% sobre US$ 177,2 bi em 2026'),('48%','Participação do Pix, ante 46% em 2026'),('42%','Participação dos cartões, ante 44%')],S,
 ('É *projeção*','Estimativa do EBANX com dados de mercado, não resultado realizado.'),
 ('Pagamento *claro* vende','Informe as formas de pagamento e deixe a compra simples para o cliente.'),
 'O EBANX projeta que o Pix movimente US$ 203,4 bi no e-commerce brasileiro em 2027, alta de 15% sobre 2026, com 48% de participação, e os cartões 42%. É projeção, não resultado. Fonte: Capital Aberto (25/11/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('instagram-organizar-destaques-do-perfil','Passo a passo Instagram','Organize os ^destaques^ do perfil','Para o visitante entender rápido',
 [('Escolha 4 temas','Por exemplo: produtos, dúvidas, entregas e bastidores.'),
  ('Atualize o conteúdo','Troque o que ficou velho e deixe o que ainda ajuda.'),
  ('Use capas simples','Ícones claros ajudam o visitante a encontrar o que quer.')],
 'Como organizar os destaques do perfil no Instagram em 3 passos: quatro temas, conteúdo atualizado e capas simples. Salve.','Salve e ^organize^ o seu','E me conta quais temas você escolheu.'))
add(D,'1400',ia('ia-ideias-de-conteudo-sem-aparecer','Conteúdo sem ^aparecer^ com IA','Para quem não quer mostrar o rosto',
 [('Diga o que você vende','Descreva o produto e o público.'),
  ('Use este prompt','Sugira 7 ideias de conteúdo para uma loja online que não mostra o rosto: mãos, produto em uso, embalagem e bastidores.'),
  ('Escolha 2 e grave','Comece pelas mais fáceis e teste por uma semana.')],
 'Como usar IA para ter ideias de conteúdo sem mostrar o rosto, em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-afiliado','O que é ^afiliado^?','Um termo comum em TikTok Shop, Shopee e Instagram.',
 ['Quem fabrica o produto','Quem divulga produtos de terceiros','Quem entrega o pedido','Um tipo de cupom'],'É a *letra B*','Afiliado divulga produtos de outras lojas e pode receber comissão pelas vendas, conforme as regras da plataforma.',
 'Confira as *regras*','Cada plataforma tem as suas condições. Leia antes de começar.',
 'Quiz: o que é afiliado? Resposta: B, quem divulga produtos de terceiros e pode ganhar comissão. Comente a letra que você marcou.'))
add(D,'2100',J('resumo-da-semana-07-a-10-01',[
 {'k':'Resumo da semana','t':'^07 a 10/01^ em poucos pontos','b':'O que vimos e o que fazer'},
 {'l':'list','k':'Novidades','t':'O que *saiu* nas notícias','items':[{'a':'Natal','t':'Abiacom projeta R$ 33,34 bi no e-commerce'},{'a':'IA','t':'Nuvemshop diz R$ 50 mi em compras por agentes de IA'},{'a':'Mercado Livre','t':'Frete e nota fiscal em 2027'},{'a':'Pix','t':'EBANX projeta US$ 203,4 bi em 2027'}]},
 {'k':'Para a nova semana','t':'*Um passo* para cada novidade','b':'Confira a margem, revise a descrição dos produtos, fale com o contador e deixe o pagamento claro.'},
 end('Salve e ^envie^ para um amigo','Quem vende online precisa ver isso.')],
 'Resumo da semana de 07 a 10/01: Natal, IA nas vendas, frete e nota fiscal, e Pix. Salve e envie para um amigo que vende online.'))

# ===================== SEG 11/01 =====================
D='2027-01-11'
S='Fonte: Diário do Comércio (15/12/2026)'
add(D,'0800',news('novidade-papelarias-volta-as-aulas-2027','Novidade: Volta às aulas','Volta às aulas 2027: papelarias de BH ^divididas^','Reportagem com lojistas de Belo Horizonte',
 [('-3,2%','Volume de vendas de livros, jornais, revistas e papelaria em MG, jan a out, sobre 2025 (IBGE)'),('+50%','Estoque ampliado por uma papelaria ouvida, que teme queda'),('~10%','Crescimento projetado por outra papelaria')],S,
 ('Poucas lojas, *vozes diferentes*','São lojas de BH ouvidas pela reportagem. O dado do IBGE cobre o segmento todo, não só material escolar, e só Minas.'),
 ('Compre *com cautela*','Se for vender material escolar, teste com poucos itens antes de ampliar estoque.'),
 'Em reportagem do Diário do Comércio, papelarias de Belo Horizonte divergem sobre a volta às aulas de 2027: uma amplia estoque e teme queda, outra projeta cerca de 10% de alta. O IBGE mostra queda de 3,2% em MG de jan a out no segmento de livros, jornais, revistas e papelaria. Não representa o Brasil. Fonte: Diário do Comércio (15/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('live-lidar-com-pergunta-repetida','Passo a passo de live','Pergunta ^repetida^ no chat? Faça assim','Sem perder o ritmo',
 [('Responda uma vez, bem','Dê a resposta completa na primeira vez.'),
  ('Fixe a informação','Use o comentário fixado ou um cartaz com preço, prazo e pagamento.'),
  ('Avise quem chegou','A cada poucos minutos, repita o essencial.')],
 'Como lidar com pergunta repetida no chat da live em 3 passos: responder bem, fixar a informação e avisar quem chegou. Salve.','Salve e ^use^ na live','E me conta a pergunta que mais se repete.'))
add(D,'1400',ia('ia-checklist-de-qualidade-do-produto','Checklist de ^qualidade^ com IA','Antes de enviar o pedido',
 [('Descreva o produto','Diga o que é e o que pode dar defeito.'),
  ('Use este prompt','Monte um checklist de 8 itens para conferir a qualidade deste produto antes de embalar e enviar.'),
  ('Adapte e use','Imprima ou salve no celular e confira cada pedido.')],
 'Como usar IA para montar um checklist de qualidade antes de enviar o pedido, em 3 passos. Comente PROMPT.'))
add(D,'1900',J('mito-a-ia-escreve-e-eu-so-publico',[
 {'k':'Mito ou verdade','t':'"A IA escreve e eu só ^publico^"','b':'Será que dá para confiar sem ler?'},
 {'k':'O que pesa','t':'A IA *erra* às vezes','b':'Ela pode errar medida, prazo ou característica. Quem responde pelo anúncio é você.'},
 {'k':'Na prática','t':'*Leia* e confira','b':'Revise números, nomes e promessas antes de publicar.'},
 {'k':'Atenção','t':'Seu *tom* importa','b':'Ajuste o texto para soar como você e como a sua loja.'},
 end('Você ^revisa^ o texto da IA?','Comente aqui embaixo.')],
 'Mito: a IA escreve e eu só publico. A IA pode errar, então leia, confira números e ajuste o tom. Você revisa o texto da IA?'))
add(D,'2100',J('plano-da-semana-11-a-17-01',[
 {'k':'Plano da semana','t':'^11 a 17/01^ em 3 prioridades','b':'Para manter o ritmo'},
 {'l':'list','k':'Prioridades','t':'O que *fazer* nos próximos dias','items':[{'a':'1','t':'Escolher o produto da semana'},{'a':'2','t':'Fazer uma live curta'},{'a':'3','t':'Revisar os números na sexta'}]},
 {'k':'Dica','t':'*Pouco*, mas toda semana','b':'Prefira prioridades pequenas e possíveis de cumprir.'},
 end('Qual é a sua ^prioridade^?','Conte nos comentários.')],
 'Plano da semana de 11 a 17/01: escolher o produto da semana, fazer uma live curta e revisar os números na sexta. Qual é a sua prioridade?'))

# ===================== TER 12/01 =====================
D='2027-01-12'
S='Fontes: BPMoney (15/12/2026) e Consumidor Moderno (02/12/2026)'
add(D,'0800',news('novidade-natal-2026-duas-projecoes','Novidade: Natal 2026','Natal 2026: duas projeções, ^dois números^','CNC e CNDL/SPC olham o Natal de formas diferentes',
 [('R$ 103,7 bi','Projeção da CNC para o Natal, alta real de 0,4% (citada em coluna do BPMoney)'),('R$ 82,9 bi','Projeção da CNDL/SPC, R$ 2 bi a menos que em 2025'),('78%','Dos consumidores aproveitam a Black Friday para antecipar compras de Natal, segundo a CNDL/SPC')],S,
 ('Não *compare direto*','São instituições e metodologias diferentes. Cada número vale para a sua pesquisa.'),
 ('Vender não é *lucrar*','A coluna do BPMoney, de opinião, lembra de olhar margem, taxas e caixa, e não só o faturamento.'),
 'Para o Natal de 2026, a CNC projeta R$ 103,7 bi (alta real de 0,4%) e a CNDL/SPC, R$ 82,9 bi. São metodologias diferentes e não dá para comparar direto. Segundo a CNDL/SPC, 78% aproveitam a Black Friday para antecipar compras. Fontes: BPMoney (15/12/2026) e Consumidor Moderno (02/12/2026). Comente QUERO.',cta='QUERO',et='Quer ^falar comigo^?'))
add(D,'1100',steps('tiktok-testar-um-gancho-por-semana','Passo a passo TikTok Shop','Teste ^um gancho^ por semana','Para descobrir o que prende o público',
 [('Escolha um tipo de gancho','Pergunta, resultado ou erro comum.'),
  ('Use em 3 vídeos','Mantenha o resto parecido para comparar.'),
  ('Compare no fim','Veja qual teve mais visualização completa e comentário.')],
 'Como testar um gancho por semana nos vídeos do TikTok Shop em 3 passos: escolher um tipo, usar em 3 vídeos e comparar. Confira as regras atuais. Salve.','Salve e ^teste^ um','E me conta qual gancho você vai usar.'))
add(D,'1400',ia('ia-resposta-para-elogio-e-pedido-de-avaliacao','Resposta a ^elogio^ e pedido de avaliação com IA','Cuidando de quem já comprou',
 [('Pegue o elogio real','Copie o que o cliente escreveu, sem nome completo.'),
  ('Use este prompt','Escreva um agradecimento curto e sincero para este elogio e convide o cliente a deixar uma avaliação, sem pressionar.'),
  ('Respeite as regras','Confira o que a plataforma permite pedir sobre avaliações.')],
 'Como usar IA para responder elogios e convidar o cliente a avaliar, sem pressionar, em 3 passos. Confira as regras da plataforma. Comente PROMPT.'))
add(D,'1900',enq('enquete-quanto-voce-confere-seus-numeros','Com que frequência você confere os seus números?',['Todo dia','Toda semana','Todo mês','Quase nunca'],
 'Enquete: com que frequência você confere os seus números? Comente a letra: A todo dia, B toda semana, C todo mês ou D quase nunca.'))
add(D,'2100',lst('uma-pergunta-para-fazer-ao-cliente','Para refletir','Uma ^pergunta^ para fazer ao cliente',
 ['O que te fez escolher este produto?','O que faltou na descrição?','O que podemos melhorar?'],
 'Uma pergunta para fazer ao cliente: o que o fez escolher o produto, o que faltou na descrição e o que melhorar. Qual você vai fazer?','Qual você ^vai fazer^?','Conte nos comentários.'))

# ===================== QUA 13/01 =====================
D='2027-01-13'
add(D,'0800',steps('plataforma-conferir-comunicados-oficiais','Passo a passo','Confira os ^comunicados^ da plataforma','Regras mudam, e você precisa saber',
 [('Abra a central do vendedor','Veja avisos, termos e mudanças de taxa ou de prazo.'),
  ('Anote o que muda','Registre datas e o que isso pede de você.'),
  ('Tire dúvidas por canal oficial','Use o suporte da plataforma ou o seu contador.')],
 'Como acompanhar os comunicados oficiais da plataforma em 3 passos: abrir a central do vendedor, anotar o que muda e tirar dúvidas por canal oficial. Salve.','Salve e ^confira^ hoje','E me conta o último aviso que você leu.'))
add(D,'1100',steps('shopee-organizar-respostas-prontas','Passo a passo Shopee','Organize ^respostas prontas^ no chat','Para atender mais rápido',
 [('Liste as dúvidas comuns','Prazo, tamanho, troca e pagamento.'),
  ('Escreva respostas curtas','Texto claro e educado, pronto para ajustar.'),
  ('Personalize sempre','Troque o nome e o detalhe do pedido antes de enviar.')],
 'Como organizar respostas prontas no chat da Shopee em 3 passos: listar dúvidas, escrever respostas curtas e personalizar. Confira as regras atuais da plataforma. Salve.','Salve e ^organize^ as suas','E me conta a dúvida mais comum.'))
add(D,'1400',ia('ia-explicar-politica-de-frete-ao-cliente','Explique o ^frete^ ao cliente com IA','Sem confusão e sem prometer prazo',
 [('Reúna as regras reais','Anote como o frete funciona na plataforma em que você vende.'),
  ('Use este prompt','Explique em 4 linhas simples como funciona o frete deste pedido. Use só estas informações: [cole aqui]. Não prometa data.'),
  ('Confira e publique','Revise com as regras atuais antes de usar na descrição ou no chat.')],
 'Como usar IA para explicar o frete ao cliente de forma simples, sem prometer prazo, em 3 passos. Comente PROMPT.'))
add(D,'1900',quiz('quiz-o-que-e-sku','O que é ^SKU^?','Um código que ajuda a organizar o estoque.',
 ['Um tipo de frete','Código de cada versão do produto','Uma taxa da plataforma','Um cupom de desconto'],'É a *letra B*','SKU é o código que identifica cada versão de um produto, por exemplo cada tamanho e cor.',
 'Use para *organizar*','Com SKU bem definido, fica mais fácil controlar estoque e evitar vender o que acabou.',
 'Quiz: o que é SKU? Resposta: B, um código que identifica cada versão do produto. Comente a letra que você marcou.'))
add(D,'2100',lst('um-habito-para-manter-em-2027','Para refletir','Um ^hábito^ para manter em 2027',
 ['Escolha um hábito pequeno','Defina o horário fixo','Marque no calendário e cumpra por 30 dias'],
 'Um hábito para manter em 2027: escolha um pequeno, defina um horário fixo e cumpra por 30 dias. Qual será o seu?','Qual será o ^seu^?','Conte nos comentários.'))

for j in jobs:
    for s in j['slides']:
        if s.get('b')=='':s.pop('b')
json.dump(jobs,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(jobs),sum(len(j['slides']) for j in jobs))
