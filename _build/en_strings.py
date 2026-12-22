# PT -> EN string pairs for the homepage. en/index.html is generated from index.html with these.
# If the PT homepage text changes, update the matching pair (the build stops if a PT string is missing).
HOME_PAIRS = [
('<html lang="pt-BR">','<html lang="en">'),
('<title>Multi+ USA · Consórcio de imóveis no Brasil para brasileiros nos EUA</title>','<title>Multi+ USA · Real estate consórcio in Brazil for Brazilians in the US</title>'),
('<meta name="claude:search" content="Site em português de consórcio de imóveis no Brasil para brasileiros que moram nos EUA. Tem um simulador que mostra a meia parcela em reais e em dólar, passos de como funciona, comparação com financiamento, perguntas frequentes e um formulário curto que abre o WhatsApp. Azul-marinho e dourado, títulos em serifa.">',
 '<meta name="claude:search" content="English version of a site about real estate consórcio in Brazil for Brazilians living in the US: dollar simulator, how it works, comparison with a mortgage, FAQ and a short form that opens WhatsApp.">'),
('<meta name="description" content="Compre seu imóvel no Brasil morando nos EUA, com consórcio sem juros e sem taxa de adesão. Cartas de R$ 100 mil a R$ 1 milhão, até 220 meses. Simule em dólar e fale em português.">',
 '<meta name="description" content="Buy property in Brazil while living in the US through a consórcio with no interest and no sign-up fee. Credit letters from R$ 100,000 to R$ 1 million, up to 220 months. Simulate in dollars.">'),
('<link rel="canonical" href="https://multimaisusa.com/">','<link rel="canonical" href="https://multimaisusa.com/en/">'),
('<meta property="og:locale" content="pt_BR">','<meta property="og:locale" content="en_US">'),
('<meta property="og:url" content="https://multimaisusa.com/">','<meta property="og:url" content="https://multimaisusa.com/en/">'),
('<meta property="og:title" content="Multi+ USA · Seu imóvel no Brasil, planejado daqui">','<meta property="og:title" content="Multi+ USA · Your home in Brazil, planned from here">'),
('<meta property="og:description" content="Consórcio de imóveis para brasileiros nos EUA. Sem juros, sem taxa de adesão. Simule em dólar e fale com a gente em português.">','<meta property="og:description" content="Real estate consórcio for Brazilians in the US. No interest, no sign-up fee. Simulate in dollars and talk to us in English or Portuguese.">'),
('"description":"Atendimento nos EUA, em português, para consórcio de imóveis no Brasil."','"description":"US-based service, in Portuguese and English, for real estate consórcio in Brazil."'),
('"name":"Posso fazer consórcio morando nos Estados Unidos?","acceptedAnswer":{"@type":"Answer","text":"Sim. A proposta, a assinatura e o acompanhamento são feitos a distância. Na simulação a gente confirma com a administradora os documentos pedidos para o seu caso."}',
 '"name":"Can I join a consórcio while living in the United States?","acceptedAnswer":{"@type":"Answer","text":"Yes. The proposal, signing and follow-up are all done remotely. In the simulation we confirm with the administrator which documents your case requires."}'),
('"name":"Consórcio tem juros?","acceptedAnswer":{"@type":"Answer","text":"Não. Os custos do consórcio são a taxa de administração e o fundo de reserva, diluídos nas parcelas e informados no contrato antes de você assinar."}',
 '"name":"Does a consórcio charge interest?","acceptedAnswer":{"@type":"Answer","text":"No. The costs are the administration fee and the reserve fund, spread across the installments and stated in the contract before you sign."}'),
('"name":"Quando eu recebo a carta de crédito?","acceptedAnswer":{"@type":"Answer","text":"Na contemplação, que acontece todo mês por sorteio ou por lance. Ninguém pode garantir a data. Dar um lance pode antecipar."}',
 '"name":"When do I get the credit letter?","acceptedAnswer":{"@type":"Answer","text":"When you are selected, which happens every month by draw or by bid. Nobody can guarantee the date. A bid can move it up."}'),
('"name":"O que é a meia parcela?","acceptedAnswer":{"@type":"Answer","text":"Até ser contemplado, você paga metade da parcela. Depois da contemplação, a parcela é recalculada sobre o saldo que falta pagar."}',
 '"name":"What is the half installment?","acceptedAnswer":{"@type":"Answer","text":"Until you are selected, you pay half the installment. After selection, the installment is recalculated on the remaining balance."}'),
('<a class="skip" href="#conteudo">Pular para o conteúdo</a>','<a class="skip" href="#conteudo">Skip to content</a>'),
('<span class="hide-m">Consórcio de imóveis no Brasil · <b>atendimento em português</b>, daqui dos EUA</span>','<span class="hide-m">Real estate consórcio in Brazil · <b>service in English and Portuguese</b>, here in the US</span>'),
('<a href="./" hreflang="pt-BR" lang="pt-BR" aria-current="true">PT</a><a href="en/" hreflang="en" lang="en">EN</a>','<a href="../" hreflang="pt-BR" lang="pt-BR">PT</a><a href="./" hreflang="en" lang="en" aria-current="true">EN</a>'),
('data-wa="Olá! Vim pelo site da Multi+ USA."','data-wa="Hi! I found you on the Multi+ USA website."'),
('aria-label="Multi+ USA, início"','aria-label="Multi+ USA, home"'),
('aria-label="Principal"','aria-label="Main"'),
('<a href="#por-que">Por que consórcio</a>','<a href="#por-que">Why consórcio</a>'),
('<a href="#simulador">Simulador</a>','<a href="#simulador">Simulator</a>'),
('<a href="#como-funciona">Como funciona</a>','<a href="#como-funciona">How it works</a>'),
('<a href="#duvidas">Dúvidas</a>','<a href="#duvidas">FAQ</a>'),
('<a class="btn btn-gold" href="#simulacao">Quero minha simulação</a>','<a class="btn btn-gold" href="#simulacao">Get my simulation</a>'),
('aria-label="Abrir menu"','aria-label="Open menu"'),
('<span class="eyebrow">Consórcio para brasileiros nos EUA</span>','<span class="eyebrow">Consórcio for Brazilians in the US</span>'),
('<h1>Seu imóvel no Brasil, <em>planejado daqui.</em></h1>','<h1>Your home in Brazil, <em>planned from here.</em></h1>'),
('<p class="lead">Você construiu a vida aqui, mas a sua raiz está no Brasil. Com o consórcio de imóveis você conquista a casa, o apartamento ou o terreno de lá, sem juros e sem precisar estar no Brasil para isso.</p>',
 '<p class="lead">You built your life here, but your roots are in Brazil. With a real estate consórcio you can get that house, apartment or land back home, with no interest and without having to be in Brazil.</p>'),
('<a class="btn btn-gold" href="#simulador">Simular em dólar','<a class="btn btn-gold" href="#simulador">Simulate in dollars'),
('data-wa="Olá! Vim pelo site da Multi+ USA e quero entender o consórcio de imóveis."','data-wa="Hi! I found you on the Multi+ USA website and want to understand the real estate consórcio."'),
('Falar no WhatsApp</a>\n      </div>','Chat on WhatsApp</a>\n      </div>'),
('<li>Sem juros</li><li>Sem taxa de adesão</li><li>Até 220 meses</li><li>Tudo a distância</li>','<li>No interest</li><li>No sign-up fee</li><li>Up to 220 months</li><li>All done remotely</li>'),
('<span class="lbl">Carta de crédito</span>','<span class="lbl">Credit letter</span>'),
('<div class="amt">R$ 1.000.000</div>','<div class="amt">R$ 1,000,000</div>'),
('<div class="credit" id="credit" aria-live="polite"><small>R$</small>1.000.000</div>','<div class="credit" id="credit" aria-live="polite"><small>R$</small>1,000,000</div>'),
('<div class="sub">Imóvel no Brasil · até 220 meses</div>','<div class="sub">Property in Brazil · up to 220 months</div>'),
('<span class="lbl">Meia parcela até a contemplação</span>\n        <div class="big">US$ 493<small>/mês</small></div>','<span class="lbl">Half installment until selection</span>\n        <div class="big">US$ 493<small>/mo</small></div>'),
('<p>R$ 2.795 por mês, câmbio de 22/12/2026. Sem juros e sem taxa de adesão.</p>','<p>R$ 2,795 a month at the Dec 22, 2026 rate. No interest and no sign-up fee.</p>'),
('Administradora autorizada pelo Banco Central</div>','Administrator authorized by the Central Bank of Brazil</div>'),
('<b>Banco Central</b>Grupos de administradora autorizada e fiscalizada','<b>Central Bank</b>Groups run by an authorized, supervised administrator'),
('<b>Tudo por escrito</b>Taxa, prazo e regras no contrato, antes de assinar','<b>All in writing</b>Fees, term and rules in the contract before you sign'),
('<b>Sem sair dos EUA</b>Proposta, assinatura e acompanhamento a distância','<b>Without leaving the US</b>Proposal, signing and follow-up done remotely'),
('<b>Em português</b>Gente daqui, que entende a sua situação','<b>In your language</b>People here who understand your situation'),
('<span class="eyebrow">Por que consórcio</span><h2>Feito para quem mora <em>aqui</em> e sonha com <em>lá.</em></h2>','<span class="eyebrow">Why consórcio</span><h2>Made for people who live <em>here</em> and dream of <em>back home.</em></h2>'),
('<p>Financiar um imóvel no Brasil morando fora costuma esbarrar em juros altos, entrada alta e exigência de renda comprovada no Brasil. O consórcio resolve de outro jeito.</p>','<p>Getting a mortgage in Brazil while living abroad usually runs into high interest, a big down payment and proof of income in Brazil. A consórcio solves it differently.</p>'),
('<h3>Sem juros de banco</h3><p>Você não paga juros. Os custos são a taxa de administração e o fundo de reserva, diluídos nas parcelas e mostrados no contrato antes de você assinar.</p>','<h3>No bank interest</h3><p>You pay no interest. The costs are the administration fee and the reserve fund, spread across the installments and shown in the contract before you sign.</p>'),
('<h3>Começa com meia parcela</h3><p>Até ser contemplado, você paga metade da parcela. Fica mais leve no orçamento enquanto você se organiza.</p>','<h3>Start with half installments</h3><p>Until you are selected, you pay half the installment. Easier on your budget while you get organized.</p>'),
('<h3>Compra à vista, no Brasil</h3><p>Contemplado, você recebe a carta de crédito e negocia o imóvel como quem paga à vista, com poder de barganha de verdade.</p>','<h3>Buy in cash, in Brazil</h3><p>Once selected, you receive the credit letter and negotiate the property as a cash buyer, with real bargaining power.</p>'),
('<span class="eyebrow">Simulador</span><h2>Quanto fica <em>por mês,</em> em dólar.</h2>','<span class="eyebrow">Simulator</span><h2>What it costs <em>per month,</em> in dollars.</h2>'),
('<p>Valores reais da tabela de consórcio de imóveis. Escolha a carta de crédito e veja a meia parcela em reais e em dólar.</p>','<p>Real numbers from the real estate consórcio table. Pick a credit letter and see the half installment in reais and dollars.</p>'),
('<label for="range">Valor da carta de crédito</label>','<label for="range">Credit letter amount</label>'),
('aria-label="Valor da carta de crédito"','aria-label="Credit letter amount"'),
('<div class="ticksr"><span>R$ 100 mil</span><span>R$ 1 milhão</span></div>','<div class="ticksr"><span>R$ 100k</span><span>R$ 1 million</span></div>'),
('aria-label="Escolha rápida"','aria-label="Quick pick"'),
('<p class="sim-note">Câmbio de referência: US$ 1 = R$ 5,671 (22/12/2026). O valor em dólar muda com o câmbio do dia em que você paga.</p>','<p class="sim-note">Reference rate: US$ 1 = R$ 5.671 (Dec 22, 2026). The dollar amount changes with the rate on the day you pay.</p>'),
('<div class="usd" id="usd">US$ 493<small>/mês</small></div>','<div class="usd" id="usd">US$ 493<small>/mo</small></div>'),
('<div class="brl" id="brl">R$ 2.795,00 por mês</div>','<div class="brl" id="brl">R$ 2,795.00 per month</div>'),
('<li><span>Prazo</span><b>até 220 meses</b></li>','<li><span>Term</span><b>up to 220 months</b></li>'),
('<li><span>Juros</span><b>não tem</b></li>','<li><span>Interest</span><b>none</b></li>'),
('<li><span>Custos</span><b>taxa de administração e fundo de reserva</b></li>','<li><span>Costs</span><b>administration fee and reserve fund</b></li>'),
('<li><span>Taxa de adesão</span><b>não tem</b></li>','<li><span>Sign-up fee</span><b>none</b></li>'),
('<li><span>Depois da contemplação</span><b>parcela recalculada sobre o saldo</b></li>','<li><span>After selection</span><b>installment recalculated on the balance</b></li>'),
('<span class="lbl">Meia parcela até a contemplação</span>\n        <div class="usd"','<span class="lbl">Half installment until selection</span>\n        <div class="usd"'),
('>Receber esta simulação no WhatsApp</a>','>Get this simulation on WhatsApp</a>'),
('<summary>Ver a tabela completa</summary>','<summary>See the full table</summary>'),
('<th>Carta de crédito</th><th>Meia parcela (R$)</th><th>Meia parcela (US$)</th>','<th>Credit letter</th><th>Half inst. (R$)</th><th>Half inst. (US$)</th>'),
('<span class="eyebrow">Como funciona</span><h2>Do plano à chave, <em>em quatro passos.</em></h2>','<span class="eyebrow">How it works</span><h2>From plan to keys, <em>in four steps.</em></h2>'),
('<p>Sem fila de banco, sem viagem ao Brasil para assinar. A gente acompanha cada etapa com você, em português.</p>','<p>No bank lines, no trip to Brazil to sign. We walk you through every step, in English or Portuguese.</p>'),
('<h3>Escolha a carta</h3><p>Você define o valor do crédito, de R$ 100 mil a R$ 1 milhão, e a parcela que cabe no seu mês.</p>','<h3>Pick your letter</h3><p>Choose the credit amount, from R$ 100,000 to R$ 1 million, and an installment that fits your month.</p>'),
('<h3>Entre no grupo</h3><p>Você assina a distância e começa a pagar as parcelas mensais junto com outras pessoas que têm o mesmo objetivo.</p>','<h3>Join the group</h3><p>Sign remotely and start paying monthly installments alongside other people with the same goal.</p>'),
('<h3>Seja contemplado</h3><p>Todo mês tem contemplação por sorteio e por lance. A data não é garantida, mas um lance pode antecipar a sua vez.</p>','<h3>Get selected</h3><p>Every month, members are selected by draw and by bid. The date isn\'t guaranteed, but a bid can move up your turn.</p>'),
('<h3>Compre no Brasil</h3><p>Com a carta liberada, você compra o imóvel à vista, dentro das regras do grupo, e segue pagando as parcelas.</p>','<h3>Buy in Brazil</h3><p>With the letter released, you buy the property in cash, within the group\'s rules, and keep paying the installments.</p>'),
('<span class="eyebrow">O que dá para fazer</span>','<span class="eyebrow">What you can do</span>'),
('<h2 style="margin-top:18px">Uma carta, <em>vários caminhos</em> de volta para casa.</h2>','<h2 style="margin-top:18px">One letter, <em>many ways</em> back home.</h2>'),
('<p class="lead" style="margin-top:22px">A carta de crédito de imóvel serve para mais do que comprar uma casa pronta. Na simulação a gente confirma o que as regras do seu grupo permitem.</p>','<p class="lead" style="margin-top:22px">A real estate credit letter does more than buy a finished house. In the simulation we confirm what your group\'s rules allow.</p>'),
('alt="Família sorrindo junta ao ar livre (imagem ilustrativa)"','alt="Family smiling together outdoors (illustrative image)"'),
('<h3>Casa ou apartamento</h3><p>Novo ou usado, para morar na volta, para a família ou para alugar.</p>','<h3>House or apartment</h3><p>New or used, to live in when you return, for family, or to rent out.</p>'),
('<h3>Terreno</h3><p>Garanta o lote agora e construa com calma, no seu tempo.</p>','<h3>Land</h3><p>Lock in the lot now and build later, at your own pace.</p>'),
('<h3>Construção ou reforma</h3><p>Levante a casa no terreno da família ou deixe o imóvel do jeito que você quer.</p>','<h3>Build or renovate</h3><p>Build on the family lot or make the property exactly how you want it.</p>'),
('<h3>Quitar financiamento</h3><p>Troque os juros de um financiamento imobiliário por uma carta sem juros.</p>','<h3>Pay off a mortgage</h3><p>Swap mortgage interest for an interest-free credit letter.</p>'),
('<span class="eyebrow">Consórcio ou financiamento</span><h2>A comparação <em>honesta.</em></h2>','<span class="eyebrow">Consórcio or mortgage</span><h2>The <em>honest</em> comparison.</h2>'),
('<p>Cada um tem seu lugar. Se você precisa do imóvel amanhã, o financiamento entrega mais rápido. Se você pode planejar, o consórcio custa bem menos.</p>','<p>Each has its place. If you need the property tomorrow, a mortgage is faster. If you can plan, a consórcio costs much less.</p>'),
('<thead><tr><th></th><th>Consórcio</th><th>Financiamento</th></tr></thead>','<thead><tr><th></th><th>Consórcio</th><th>Mortgage</th></tr></thead>'),
('<tr><td>Juros</td><td><span class="yes">Não tem</span></td><td><span class="no">Tem, e somam muito em 20 anos</span></td></tr>','<tr><td>Interest</td><td><span class="yes">None</span></td><td><span class="no">Yes, and it adds up over 20 years</span></td></tr>'),
('<tr><td>Custo</td><td>Taxa de administração e fundo de reserva, informados no contrato</td><td>Juros, seguros e tarifas do banco</td></tr>','<tr><td>Cost</td><td>Administration fee and reserve fund, stated in the contract</td><td>Interest, insurance and bank fees</td></tr>'),
('<tr><td>Entrada</td><td><span class="yes">Não exige</span></td><td><span class="no">Geralmente exige</span></td></tr>','<tr><td>Down payment</td><td><span class="yes">Not required</span></td><td><span class="no">Usually required</span></td></tr>'),
('<tr><td>Morando fora do Brasil</td><td><span class="yes">Feito a distância</span></td><td><span class="no">Costuma exigir renda e vínculo no Brasil</span></td></tr>','<tr><td>Living outside Brazil</td><td><span class="yes">Done remotely</span></td><td><span class="no">Usually needs income and ties in Brazil</span></td></tr>'),
('<tr><td>Quando você recebe</td><td>Na contemplação, sem data garantida</td><td>Logo após a aprovação</td></tr>','<tr><td>When you get it</td><td>When selected, no guaranteed date</td><td>Right after approval</td></tr>'),
('<p class="cmp-note">Comparação geral, para orientar. As condições de cada financiamento dependem do banco e do seu perfil.</p>','<p class="cmp-note">General comparison, for guidance. Each mortgage\'s terms depend on the bank and your profile.</p>'),
('alt="Vista do Pão de Açúcar e da Baía de Botafogo, no Rio de Janeiro"','alt="Sugarloaf Mountain and Botafogo Bay, Rio de Janeiro"'),
('<span class="eyebrow">Quem somos</span>','<span class="eyebrow">Who we are</span>'),
('<p class="quote">“Assim como você, a gente não veio pra cá pro resto da vida. <em>A nossa raiz está no Brasil.</em>”</p>','<p class="quote">“Just like you, we didn\'t come here for the rest of our lives. <em>Our roots are in Brazil.</em>”</p>'),
('<p class="lead" style="margin-top:22px">A Multi+ USA é a Multi+ nos Estados Unidos: atendimento daqui, em Connecticut, para brasileiros que querem conquistar o imóvel no Brasil sem depender de banco.</p>','<p class="lead" style="margin-top:22px">Multi+ USA is Multi+ in the United States: service from here in Connecticut for Brazilians who want a home in Brazil without depending on a bank.</p>'),
('<b>Daqui dos EUA</b><span>Atendimento a partir de Brookfield, CT, no seu fuso horário e no seu idioma.</span>','<b>Here in the US</b><span>Service from Brookfield, CT, in your time zone and your language.</span>'),
('<b>Sem pressa e sem pressão</b><span>A gente explica, compara e manda tudo por escrito. Você decide quando estiver seguro.</span>','<b>No rush, no pressure</b><span>We explain, compare and send everything in writing. You decide when you feel sure.</span>'),
('<b>Sem promessa falsa</b><span>Ninguém pode garantir a data da contemplação. Se alguém garantir, desconfie.</span>','<b>No false promises</b><span>Nobody can guarantee a selection date. If someone does, be wary.</span>'),
('<span class="eyebrow">Simulação gratuita</span>','<span class="eyebrow">Free simulation</span>'),
('<h2 style="margin-top:18px;color:#fff">Receba a sua simulação <em class="gold">personalizada.</em></h2>','<h2 style="margin-top:18px;color:#fff">Get your <em class="gold">personalized</em> simulation.</h2>'),
('<p class="lead" style="margin-top:22px">Conte o básico e a gente responde no WhatsApp com a parcela, a taxa de administração e o prazo, tudo por escrito e sem compromisso.</p>','<p class="lead" style="margin-top:22px">Tell us the basics and we\'ll reply on WhatsApp with the installment, administration fee and term, all in writing and with no obligation.</p>'),
('<b>Leva 30 segundos.</b> Só o básico.','<b>Takes 30 seconds.</b> Just the basics.'),
('<b>Resposta em português,</b> por quem entende a vida aqui.','<b>Answers in English or Portuguese,</b> from people who know life here.'),
('<b>Sem spam.</b> Seus dados servem só para responder você.','<b>No spam.</b> Your details are only used to answer you.'),
('<h3>Quero minha simulação</h3>','<h3>Get my simulation</h3>'),
('<p class="sub">Grátis e sem compromisso.</p>','<p class="sub">Free, no obligation.</p>'),
('<span>Seu nome</span><input name="name" autocomplete="name" required placeholder="Nome e sobrenome">','<span>Your name</span><input name="name" autocomplete="name" required placeholder="First and last name">'),
('<span>E-mail <small>(opcional)</small></span><input name="email" type="email" autocomplete="email" placeholder="voce@email.com"','<span>Email <small>(optional)</small></span><input name="email" type="email" autocomplete="email" placeholder="you@email.com"'),
('<span>Estado onde mora</span>','<span>State you live in</span>'),
('<option value="">Escolha</option>\n            <option>Connecticut</option>','<option value="">Choose</option>\n            <option>Connecticut</option>'),
('<option>Outro estado</option>','<option>Other state</option>'),
('<span>Carta de crédito</span>\n          <select','<span>Credit letter</span>\n          <select'),
('<option value="">Escolha</option>\n            <option>R$ 100 mil</option><option>R$ 200 mil</option><option>R$ 300 mil</option><option>R$ 400 mil</option><option>R$ 500 mil</option><option>R$ 800 mil</option><option>R$ 1 milhão</option><option>Ainda não sei</option>',
 '<option value="">Choose</option>\n            <option>R$ 100k</option><option>R$ 200k</option><option>R$ 300k</option><option>R$ 400k</option><option>R$ 500k</option><option>R$ 800k</option><option>R$ 1 million</option><option>Not sure yet</option>'),
('<span>Autorizo a Multi+ USA a usar estes dados para responder ao meu pedido e entrar em contato pelo WhatsApp, telefone ou e-mail, conforme a <a href="privacidade/">Política de Privacidade</a>.</span>','<span>I allow Multi+ USA to use these details to answer my request and contact me by WhatsApp, phone or email, under the <a href="privacy/">Privacy Policy</a>.</span>'),
('<button class="btn btn-gold" type="button" id="leadBtn">Receber minha simulação','<button class="btn btn-gold" type="button" id="leadBtn">Get my simulation'),
('<p class="fine">Ao enviar, o WhatsApp abre com o seu pedido pronto para mandar.</p>','<p class="fine">When you submit, WhatsApp opens with your request ready to send.</p>'),
('<div><span class="eyebrow">Blog</span><h2>Para decidir <em>com calma.</em></h2></div>','<div><span class="eyebrow">Blog</span><h2>Decide <em>with confidence.</em></h2></div>'),
('<p>Guias diretos, em português, para quem mora nos EUA e quer entender o consórcio antes de entrar. <a href="blog/">Ver todos os artigos</a></p>','<p>Straightforward guides for people in the US who want to understand a consórcio before joining. <a href="blog/">See all articles</a></p>'),
('<span class="eyebrow">Dúvidas</span>','<span class="eyebrow">FAQ</span>'),
('<h2 style="margin-top:18px">O que todo mundo <em>pergunta</em> antes de entrar.</h2>','<h2 style="margin-top:18px">What everyone <em>asks</em> before joining.</h2>'),
('<p class="lead" style="margin-top:22px">Não achou a sua? <a href="https://wa.me/14752069136" data-wa="Olá! Tenho uma dúvida sobre o consórcio.">Pergunte no WhatsApp</a>.</p>','<p class="lead" style="margin-top:22px">Didn\'t find yours? <a href="https://wa.me/14752069136" data-wa="Hi! I have a question about the consórcio.">Ask on WhatsApp</a>.</p>'),
('<summary>Posso fazer consórcio morando nos Estados Unidos?<i></i></summary><p>Sim. A proposta, a assinatura e o acompanhamento são feitos a distância. Na simulação a gente confirma com a administradora quais documentos são pedidos no seu caso.</p>',
 '<summary>Can I join a consórcio while living in the United States?<i></i></summary><p>Yes. The proposal, signing and follow-up are all done remotely. In the simulation we confirm with the administrator which documents your case requires.</p>'),
('<summary>Consórcio tem juros?<i></i></summary><p>Não. Os custos do consórcio são a taxa de administração e o fundo de reserva, diluídos nas parcelas e informados no contrato antes de você assinar. A parcela e o crédito também são reajustados periodicamente por um índice previsto no contrato.</p>',
 '<summary>Does a consórcio charge interest?<i></i></summary><p>No. The costs are the administration fee and the reserve fund, spread across the installments and stated in the contract before you sign. The installment and the credit are also adjusted periodically by an index set in the contract.</p>'),
('<summary>O que é a meia parcela?<i></i></summary><p>Até ser contemplado, você paga metade da parcela. Depois da contemplação, a parcela é recalculada sobre o saldo que falta pagar. A gente mostra esse valor na simulação.</p>',
 '<summary>What is the half installment?<i></i></summary><p>Until you are selected, you pay half the installment. After selection, the installment is recalculated on the remaining balance. We show that amount in your simulation.</p>'),
('<summary>Quando eu recebo a carta de crédito?<i></i></summary><p>Na contemplação, que acontece todo mês por sorteio ou por lance. Ninguém pode garantir a data. Oferecer um lance pode antecipar a sua contemplação.</p>',
 '<summary>When do I get the credit letter?<i></i></summary><p>When you are selected, which happens every month by draw or by bid. Nobody can guarantee the date. Placing a bid can move it up.</p>'),
('<summary>O que é lance?<i></i></summary><p>É um valor que você oferece para tentar ser contemplado antes. Quem oferece o maior lance no mês, dentro das regras do grupo, é contemplado. As regras de lance são explicadas antes de você assinar.</p>',
 '<summary>What is a bid?<i></i></summary><p>An amount you offer to try to be selected sooner. Whoever offers the highest bid that month, within the group\'s rules, is selected. The bid rules are explained before you sign.</p>'),
('<summary>Eu pago em dólar ou em reais?<i></i></summary><p>A parcela é em reais. O valor em dólar que mostramos é uma referência pelo câmbio do dia, e muda conforme a cotação.</p>',
 '<summary>Do I pay in dollars or reais?<i></i></summary><p>Installments are in reais. The dollar amount we show is a reference at the day\'s exchange rate, and it changes with the rate.</p>'),
('<summary>E se eu precisar sair do grupo?<i></i></summary><p>É possível desistir. O valor pago é devolvido conforme as regras do contrato e da legislação do consórcio, normalmente quando a sua cota for sorteada ou ao fim do grupo. A gente explica isso antes da assinatura.</p>',
 '<summary>What if I need to leave the group?<i></i></summary><p>You can drop out. What you paid is returned under the contract and consórcio law, usually when your share is drawn or when the group ends. We explain this before you sign.</p>'),
('<summary>Quem administra o consórcio?<i></i></summary><p>Os grupos são de uma administradora autorizada e fiscalizada pelo Banco Central do Brasil. O nome dela, as regras do grupo e todas as taxas vêm na proposta e no contrato.</p>',
 '<summary>Who runs the consórcio?<i></i></summary><p>The groups belong to an administrator authorized and supervised by the Central Bank of Brazil. Its name, the group rules and every fee are in the proposal and contract.</p>'),
('<h2>A sua casa no Brasil começa com <em class="gold">uma conversa.</em></h2>','<h2>Your home in Brazil starts with <em class="gold">a conversation.</em></h2>'),
('data-wa="Olá! Vim pelo site da Multi+ USA e quero fazer uma simulação.">Falar no WhatsApp','data-wa="Hi! I found you on the Multi+ USA website and want a simulation.">Chat on WhatsApp'),
('<p style="margin:0;max-width:320px">Consórcio de imóveis no Brasil para brasileiros que moram nos Estados Unidos.</p>','<p style="margin:0;max-width:320px">Real estate consórcio in Brazil for Brazilians living in the United States.</p>'),
('<li><a href="#por-que">Por que consórcio</a></li><li><a href="#simulador">Simulador</a></li><li><a href="#como-funciona">Como funciona</a></li><li><a href="#duvidas">Dúvidas</a></li>','<li><a href="#por-que">Why consórcio</a></li><li><a href="#simulador">Simulator</a></li><li><a href="#como-funciona">How it works</a></li><li><a href="#duvidas">FAQ</a></li>'),
('<h4>Contato</h4>','<h4>Contact</h4>'),
('<li><a href="privacidade/">Política de Privacidade</a></li>','<li><a href="privacy/">Privacy Policy</a></li>'),
('<p style="margin:0">Consórcio de imóveis. A contemplação acontece por sorteio ou lance, sem data garantida. Meia parcela até a contemplação; depois dela, a parcela é recalculada sobre o saldo devedor. Os custos do consórcio são a taxa de administração e o fundo de reserva, informados no contrato; parcela e crédito são reajustados periodicamente por índice previsto no contrato. Valores, prazos e condições dependem da tabela vigente da administradora e da disponibilidade de cotas. Conversão para dólar aproximada, pelo câmbio de 22/12/2026 (US$ 1 = R$ 5,671), sujeita à variação cambial.</p>',
 '<p style="margin:0">Real estate consórcio. Selection happens by draw or bid, with no guaranteed date. Half installment until selection; after that, the installment is recalculated on the remaining balance. The costs are the administration fee and the reserve fund, stated in the contract; installment and credit are adjusted periodically by an index set in the contract. Amounts, terms and conditions depend on the administrator\'s current table and share availability. Dollar conversion is approximate, at the Dec 22, 2026 rate (US$ 1 = R$ 5.671), and changes with the exchange rate.</p>'),
('Multi+ é marca da Multi+ Seguros e Soluções Financeiras, usada com autorização.','Multi+ is a brand of Multi+ Seguros e Soluções Financeiras, used with permission.'),
('aria-label="Falar no WhatsApp"','aria-label="Chat on WhatsApp"'),
('<a class="btn btn-line" href="#simulador">Simular</a>','<a class="btn btn-line" href="#simulador">Simulate</a>'),
# script
('var brl=function(n,d){return n.toLocaleString("pt-BR",{minimumFractionDigits:d,maximumFractionDigits:d})};','var brl=function(n,d){return n.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d})};'),
('var short=function(v){return v>=1e6?"R$ 1 milhão":"R$ "+(v/1000)+" mil"};','var short=function(v){return v>=1e6?"R$ 1M":"R$ "+(v/1000)+"k"};'),
('"<small>/mês</small>"','"<small>/mo</small>"'),
('+" por mês";','+" per month";'),
('wa("Olá! Fiz a simulação no site da Multi+ USA: carta de crédito de R$ "+brl(row[0],0)+", meia parcela de R$ "+brl(row[1],2)+" (cerca de US$ "+usd+"/mês). Quero receber a simulação completa.")',
 'wa("Hi! I used the simulator on the Multi+ USA website: credit letter of R$ "+brl(row[0],0)+", half installment of R$ "+brl(row[1],2)+" (about US$ "+usd+"/month). I would like the full simulation.")'),
('origem:"multimaisusa.com"','origem:"multimaisusa.com/en"'),
('var msg="Olá! Quero uma simulação de consórcio de imóvel.\\n\\nNome: "+d.nome+"\\nWhatsApp: "+d.whatsapp+(d.email?"\\nE-mail: "+d.email:"")+"\\nMoro em: "+d.estado+"\\nCarta de crédito: "+d.credito;',
 'var msg="Hi! I would like a real estate consórcio simulation.\\n\\nName: "+d.nome+"\\nWhatsApp: "+d.whatsapp+(d.email?"\\nEmail: "+d.email:"")+"\\nI live in: "+d.estado+"\\nCredit letter: "+d.credito;'),
]

PRIVACY_EN = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy Policy · Multi+ USA</title>
<meta name="description" content="How Multi+ USA uses the information sent through the website and WhatsApp.">
<link rel="canonical" href="https://multimaisusa.com/en/privacy/">
<link rel="alternate" hreflang="pt-BR" href="https://multimaisusa.com/privacidade/">
<link rel="alternate" hreflang="en" href="https://multimaisusa.com/en/privacy/">
<meta name="theme-color" content="#041b47">
<link rel="icon" type="image/png" href="../../favicon.png">
<link rel="stylesheet" href="../../assets/site.css">
<style>.doc{max-width:760px;padding:90px 0 120px}.doc h1{font-size:clamp(40px,5vw,60px);margin:18px 0 30px}.doc h2{font-size:28px;margin:44px 0 12px}.doc p,.doc li{color:var(--muted)}</style>
</head>
<body>
<header class="hdr scrolled"><div class="wrap"><a class="brand" href="../"><img src="../../assets/logo-white-web.png" alt="Multi+ USA" width="228" height="42"></a><span class="top-r"><span class="lang"><a href="../../privacidade/" hreflang="pt-BR" lang="pt-BR">PT</a><a href="./" hreflang="en" lang="en" aria-current="true">EN</a></span><a class="btn btn-gold" style="height:46px;padding:0 22px;font-size:15px" href="../#simulacao">Get my simulation</a></span></div></header>
<main class="wrap doc">
<span class="eyebrow">Legal</span>
<h1>Privacy Policy</h1>
<p>Updated December 22, 2026.</p>
<h2>What we collect</h2>
<p>When you ask for a simulation, we collect what you enter: your name, WhatsApp number, email (if you give it), the state you live in and the credit letter amount you have in mind. We also record basic visit information, such as the page you came from, to know which ads and pages bring requests. If you message us on WhatsApp, we also receive the messages you send.</p>
<h2>How we use it</h2>
<p>We use this information only to answer your request, prepare your simulation and follow up on your consórcio proposal if you decide to go ahead. We do not sell or rent your information.</p>
<h2>Who we share it with</h2>
<p>If you decide to sign up, the information needed for the proposal is sent to the consórcio administrator. We store requests in our customer management system (GoHighLevel) and use messaging tools, such as WhatsApp, phone and email, to talk with you.</p>
<h2>How long we keep it</h2>
<p>We keep your information while we are helping you or have a relationship with you, and for as long as the law requires.</p>
<h2>Your rights</h2>
<p>You can ask at any time to see, correct or delete your information, or to stop receiving messages. Just write to our WhatsApp, (475) 206-9136.</p>
<h2>Contact</h2>
<p>Multi+ USA · Brookfield, Connecticut, USA · WhatsApp (475) 206-9136.</p>
</main>
<footer><div class="wrap"><div class="legal"><p style="margin:0">© 2026 Multi+ USA.</p></div></div></footer>
</body>
</html>
"""
