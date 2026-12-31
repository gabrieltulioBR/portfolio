"""Gera a versão em inglês (en/) a partir das páginas em português.

Depois de mudar um texto em português, atualize o par aqui e rode: python premiere-hub/traduzir.py
O script para se um texto daqui sumiu da página ou se sobrou português na versão em inglês.
"""
import html
import re
from pathlib import Path

HERE = Path(__file__).parent

HOME = [
    # Caminhos: a página em inglês fica uma pasta abaixo.
    ('href="../"', 'href="../../"'),
    ('./favicon.svg', '../favicon.svg'),
    ('./media/', '../media/'),
    ('./privacidade/', './privacy/'),
    ('<html lang="pt-BR">', '<html lang="en">'),
    ('content="https://gabrieltuliobr.github.io/portfolio/premiere-hub/"', 'content="https://gabrieltuliobr.github.io/portfolio/premiere-hub/en/"'),
    ('href="./en/" hreflang="en" lang="en" title="English version">EN<', 'href="../" hreflang="pt-BR" lang="pt-BR" title="Versão em português">PT<'),
    # Cabeçalho
    ('Premiere Hub: plugin para Premiere Pro com Auto-Cut e legendas', 'Premiere Hub: Premiere Pro plugin with Auto-Cut and captions'),
    ('Plugin para Adobe Premiere Pro no Windows: corte de silêncio automático (Auto-Cut), Auto-Zoom, legendas offline com Whisper, capítulos e nivelador de voz. Baixe grátis.', 'Plugin for Adobe Premiere Pro on Windows: automatic silence removal (Auto-Cut), Auto-Zoom, offline captions with Whisper, chapters and voice leveler. Free download.'),
    ('content="pt_BR"', 'content="en_US"'),
    ('rel="canonical" href="https://gabrieltuliobr.github.io/portfolio/premiere-hub/"', 'rel="canonical" href="https://gabrieltuliobr.github.io/portfolio/premiere-hub/en/"'),
    ('"url": "https://gabrieltuliobr.github.io/portfolio/premiere-hub/"', '"url": "https://gabrieltuliobr.github.io/portfolio/premiere-hub/en/"'),
    ('premiere-hub/?_x_tr_sl=pt&amp;', 'premiere-hub/en/?_x_tr_sl=en&amp;'),
    ('Outros idiomas (Google Tradutor)', 'Other languages (Google Translate)'),
    ('Auto-Cut, Auto-Zoom, legendas offline, capítulos, nivelador de voz, Packs, colar imagem e Ease Studio. Versão 1.1.7 para Windows.', 'Auto-Cut, Auto-Zoom, offline captions, chapters, voice leveler, Packs, image paste and Ease Studio. Version 1.1.7 for Windows.'),
    ('Corte de silêncios, Auto-Zoom e legendas offline no Premiere Pro. Versão 1.1.7.', 'Silence removal, Auto-Zoom and offline captions in Premiere Pro. Version 1.1.7.'),
    ('aria-label="Navegação principal"', 'aria-label="Main navigation"'),
    ('>Ferramentas</a>', '>Tools</a>'),
    ('>Planos</a>', '>Plans</a>'),
    ('<span>Baixar</span>', '<span>Download</span>'),
    # Abertura
    ('Automação e IA na timeline do Premiere Pro.', 'Automation and AI in your Premiere Pro timeline.'),
    ('Extensão CEP com Engine local. A versão 1.1.7 tem Auto-Cut, Auto-Zoom, legendas offline, capítulos, nivelador de voz, Packs, colar imagem e Ease Studio.', 'A CEP extension with a local Engine. Version 1.1.7 includes Auto-Cut, Auto-Zoom, offline captions, chapters, a voice leveler, Packs, image paste and Ease Studio. The panel is in Portuguese for now.'),
    ('A 2.0 está em desenvolvimento.\n', 'Version 2.0 is in development.\n'),
    ('<span>Baixar Grátis</span>', '<span>Download Free</span>'),
    ('Ver ferramentas', 'See the tools'),
    ('Seu navegador não suporta vídeo HTML5.', 'Your browser does not support HTML5 video.'),
    # Ferramentas
    ('O que vem na 1.1.7', "What's in 1.1.7"),
    ('A mídia é processada no seu computador, pela Engine local.', 'Your media is processed on your own computer by the local Engine.'),
    ('Detecta silêncios, mostra a waveform e você revisa os cortes antes de aplicar.', 'Finds silences and shows the waveform, so you can review the cuts before applying them.'),
    ('Prévia dos movimentos, ritmo e intensidade, na camada de ajuste ou no clipe.', 'Preview the moves, pace and intensity, on an adjustment layer or on the clip itself.'),
    ('Legendas offline</h3>', 'Offline captions</h3>'),
    ('Transcreve com Whisper no seu PC. Trilha editável ou animação.', 'Transcribes with Whisper on your PC. Editable caption track or animated captions.'),
    ('>Capítulos</h3>', '>Chapters</h3>'),
    ('Gera capítulos, deixa ajustar títulos e horários e cria os marcadores.', 'Generates chapters, lets you adjust titles and times, and creates the markers.'),
    ('>Nivelador de voz</h3>', '>Voice leveler</h3>'),
    ('Quatro passadas no FFmpeg, com alvo em LUFS.', 'Four FFmpeg passes with a LUFS target.'),
    ('Suas pastas de SFX, músicas e vídeos dentro do painel.', 'Your SFX, music and video folders inside the panel.'),
    ('>Colar imagem</h3>', '>Image paste</h3>'),
    ('A imagem do Ctrl+C vira PNG e vai para a agulha.', 'The image you copied with Ctrl+C becomes a PNG and lands at the playhead.'),
    ('Curvas Bézier para keyframes, com presets.', 'Bézier curves for keyframes, with presets.'),
    # Planos
    ('>Planos</h2>', '>Plans</h2>'),
    ('No plano Grátis, o MCP Server e a chave própria (BYOK / Ollama) funcionam com as ferramentas base; as demais seguem o plano. Os planos pagos incluem cota pronta do Muca sem configurar nenhuma API.', 'On the Free plan, the MCP Server and your own key (BYOK / Ollama) work with the base tools; the others follow your plan. Paid plans include a ready-to-use quota for Muca, the built-in editing assistant, with no API to set up. Prices are in Brazilian reais (R$), and checkout is on Kiwify, a Brazilian platform.'),
    ('Pré-venda da 2.0.', '2.0 presale.'),
    ('O que está descrito nos planos pagos ainda não existe no download atual (1.1.7). A 2.0 está em desenvolvimento, com entrega prevista até 28 de fevereiro de 2027. Se atrasar, você pode cancelar e pedir seu dinheiro de volta. A assinatura é mensal e a cobrança começa na compra, antes da entrega. Você pode desistir em até 7 dias e receber o valor de volta:', 'What the paid plans describe is not in the current download (1.1.7) yet. Version 2.0 is in development and is expected by February 28, 2027. If it is late, you can cancel and ask for your money back. The subscription is monthly, and billing starts when you buy, before delivery. You can change your mind within 7 days and get a refund:'),
    ('pedir reembolso na Kiwify', 'request a refund on Kiwify'),
    ('Cupom vale só na primeira cobrança.', 'Coupons apply to the first charge only.'),
    ('A 2.0 vai exigir Windows 10 ou 11 e Premiere Pro 15.4 (2021) ou mais novo.', '2.0 will require Windows 10 or 11 and Premiere Pro 15.4 (2021) or newer.'),
    ('Quem vende:', 'Seller:'),
    ('pessoa física. Loja virtual, sem atendimento presencial. Contato:', 'an individual based in Brazil. Online store, with no in-person service. Contact:'),
    ('Endereço: Rua', 'Address: Rua'),
    ('CEP 54100-275.', 'postal code 54100-275, Brazil.'),
    ('        CPF ', '        CPF (Brazilian taxpayer ID) '),
    ('>Grátis</h3>', '>Free</h3>'),
    ('Para sempre', 'Forever'),
    ('/ mês</span>', '/ month</span>'),
    ('R$ 19,90', 'R$ 19.90'),
    ('R$ 59,90', 'R$ 59.90'),
    ('Teste de 7 dias com todas as ferramentas. Depois, as ferramentas base continuam grátis, inclusive por MCP ou chave própria.', '7-day trial with every tool. After that, the base tools stay free, including through MCP or your own key.'),
    ('<td>Trial 7 dias</td>', '<td>7-day trial</td>'),
    ('BYOK / Ollama, com as ferramentas do plano', 'BYOK / Ollama, with your plan\'s tools'),
    ('Trial de 7 dias: <strong>15 ações no Muca</strong> + missões bônus', '7-day trial: <strong>15 Muca actions</strong> + bonus missions'),
    ('</strong> e chave própria / Ollama com as ferramentas base', '</strong> and your own key / Ollama with the base tools'),
    ('Ferramentas base: Corte de silêncios, Packs e Marcadores', 'Core tools: silence removal, Packs and Markers'),
    ('Baixar a 1.1.7', 'Download 1.1.7'),
    ('Uso semanal', 'Weekly use'),
    ('Cota mensal pronta no Muca + automação de zoom, legendas e voz.', 'Ready-to-use monthly Muca quota + zoom, caption and voice automation.'),
    ('<strong>200 ações/mês no Muca</strong> sem configurar API externa', '<strong>200 Muca actions/month</strong> with no external API to set up'),
    ('Tudo do Grátis + Auto-Zoom, Legendas e Nivelador LUFS', 'Everything in Free + Auto-Zoom, Captions and LUFS Leveler'),
    ('Indique e ganhe: <strong>+80 ações</strong> por amigo assinante', 'Refer and earn: <strong>+80 actions</strong> per friend who subscribes'),
    ('Comprar Starter na pré-venda', 'Buy Starter in presale'),
    ('>Completo</span>', '>Complete</span>'),
    ('Volume alto de edição com vícios PT-BR, detecção de cenas e pacote YouTube.', 'High-volume editing with Brazilian Portuguese filler-word removal, scene detection and the YouTube pack.'),
    ('<strong>800 ações/mês no Muca</strong> com prioridade no proxy', '<strong>800 Muca actions/month</strong> with proxy priority'),
    ('Tudo do Starter + Vícios PT-BR, Cenas e Capítulos/YouTube', 'Everything in Starter + filler words (Brazilian Portuguese), Scenes and Chapters/YouTube'),
    ('Indique e ganhe: <strong>+100 ações</strong> por amigo assinante', 'Refer and earn: <strong>+100 actions</strong> per friend who subscribes'),
    ('Comprar Pro na pré-venda', 'Buy Pro in presale'),
    # Tabela
    ('Comparação rápida entre planos', 'Quick plan comparison'),
    ('<th>Recurso</th>', '<th>Feature</th>'),
    ('<th>Grátis</th>', '<th>Free</th>'),
    ('Ações no Muca (proxy pronto)', 'Muca actions (ready-to-use proxy)'),
    ('200 / mês', '200 / month'),
    ('800 / mês', '800 / month'),
    ('Auto-Cut, Packs locais e Marcadores', 'Auto-Cut, local Packs and Markers'),
    ('Auto-Zoom, Legendas IA e Nivelador LUFS', 'Auto-Zoom, AI Captions and LUFS Leveler'),
    ('Vícios PT-BR, Cenas FFmpeg e Pack YouTube', 'Filler words (Brazilian Portuguese), FFmpeg Scenes and YouTube Pack'),
    ('Bônus por indicação paga', 'Bonus per paid referral'),
    ('+10 (missão)', '+10 (mission)'),
    ('<td>+80 ações</td>', '<td>+80 actions</td>'),
    ('">+100 ações</td>', '">+100 actions</td>'),
    ('Computadores por License Key', 'Computers per License Key'),
    # Missões
    ('Missões no trial grátis', 'Free trial missions'),
    ('No período de teste, as missões contam sozinhas quando você usa a ferramenta e somam até +25 ações no Muca.', 'During the trial, missions count by themselves when you use each tool, adding up to 25 Muca actions.'),
    ('+5 1º Auto-Cut', '+5 First Auto-Cut'),
    ('+5 1ª legenda', '+5 First captions'),
    ('+5 1º pedido ao Muca', '+5 First Muca request'),
    ('+10 1ª indicação', '+10 First referral'),
    ('>Indique e ganhe</h3>', '>Refer and earn</h3>'),
    ('Todo editor recebe um código único <code>PH-XXXXXX</code> no painel. Envie o seu link de indicação: quando um amigo assina por ele, o bônus entra automaticamente na sua conta.', 'Every editor gets a unique <code>PH-XXXXXX</code> code in the panel. Share your referral link: when a friend subscribes through it, the bonus is added to your account automatically.'),
    ('Starter: +80 ações', 'Starter: +80 actions'),
    ('Pro: +100 ações', 'Pro: +100 actions'),
    # Download
    ('Download e instalação', 'Download and install'),
    ('O link consulta automaticamente o manifesto oficial (Cloudflare Worker → GitHub Pages → GitHub Releases) com checksum SHA-256.', 'The link checks the official manifest automatically (Cloudflare Worker → GitHub Pages → GitHub Releases), with a SHA-256 checksum.'),
    ('Pacote completo da extensão CEP + Engine local + instalador automatizado para Windows.', 'Full package: CEP extension + local Engine + automated installer for Windows.'),
    ('Buscando notas da versão mais recente...', 'Looking for the latest version...'),
    ('Baixar ZIP Oficial (v1.1.7)', 'Download Official ZIP (v1.1.7)'),
    ('Integridade SHA-256', 'SHA-256 integrity'),
    ('>Verificável</span>', '>Verifiable</span>'),
    ('Confira o hash do pacote antes de instalar no Premiere Pro.', 'Check the package hash before installing it in Premiere Pro.'),
    ('Consultando...', 'Checking...'),
    ('>Copiar</button>', '>Copy</button>'),
    ('Fonte: verificando...', 'Source: checking...'),
    ('Baixe e extraia o ZIP', 'Download and extract the ZIP'),
    ('Extraia o pacote em uma pasta temporária no Windows.', 'Extract the package to a temporary folder on Windows.'),
    ('Instale na pasta CEP', 'Install to the CEP folder'),
    ('Feche o Premiere e execute <code>instalar-tudo.bat</code>. Ele faz backup e instala em:', 'Close Premiere and run <code>instalar-tudo.bat</code>. It makes a backup and installs to:'),
    ('Abra no Premiere Pro', 'Open it in Premiere Pro'),
    ('Acesse <strong>Janela → Extensões → Premiere Hub</strong>. A Engine local sobe automaticamente.', 'Go to <strong>Window → Extensions → Premiere Hub</strong>. The local Engine starts automatically.'),
    # Perguntas
    ('Perguntas frequentes', 'Frequently asked questions'),
    ('Preço, requisitos e compatibilidade da versão 1.1.7.', 'Price, requirements and compatibility for version 1.1.7.'),
    ('Quanto custa?', 'How much does it cost?'),
    ('A versão 1.1.7 é gratuita.', 'Version 1.1.7 is free.'),
    ('O que é uma ação no Muca?', 'What is a Muca action?'),
    ('É uma chamada à IA. Um pedido simples gasta 1 ação. Um pedido que usa ferramentas do painel pode gastar até 4.', 'It is one call to the AI. A simple request uses 1 action. A request that uses panel tools can use up to 4.'),
    ('O que preciso ter instalado?', 'What do I need to have installed?'),
    ('Na versão 1.1.7: Windows 10/11, Premiere Pro e Node.js 22 ou mais novo. Para trabalhar com mídia, FFmpeg. Para legendas e capítulos, Whisper.cpp com um modelo GGML multilíngue. Essas ferramentas não vêm no ZIP. Na 2.0, o instalador já traz tudo isso: só precisa de Windows 10/11, Premiere Pro 2021 (15.4) ou mais novo e 1,2 GB livres.', 'In version 1.1.7: Windows 10/11, Premiere Pro and Node.js 22 or newer. To work with media, FFmpeg. For captions and chapters, Whisper.cpp with a multilingual GGML model. These tools are not included in the ZIP. In 2.0, the installer includes all of them: you only need Windows 10/11, Premiere Pro 2021 (15.4) or newer, and 1.2 GB of free space.'),
    ('Meus vídeos vão para a nuvem?', 'Are my videos sent to the cloud?'),
    ('Não. Vídeo e áudio são processados no seu computador. O painel usa a internet para verificar atualizações.', 'No. Video and audio are processed on your computer. The panel uses the internet to check for updates.'),
    ('Funciona em qual Premiere?', 'Which Premiere versions does it work with?'),
    ('O manifesto aceita o Premiere Pro 12 (CC 2018) em diante, mas nem todas as versões foram testadas. A homologação da timeline é parcial: teste as edições em uma cópia do projeto.', 'The manifest accepts Premiere Pro 12 (CC 2018) and later, but not every version has been tested. Timeline testing is partial, so try your edits on a copy of the project.'),
    # Rodapé e aviso
    ('Adobe e Adobe Premiere Pro são marcas registradas da Adobe Inc. Projeto independente criado por Gabriel Túlio.', 'Adobe and Adobe Premiere Pro are registered trademarks of Adobe Inc. Independent project created by Gabriel Túlio.'),
    ('Privacidade e cookies</a>', 'Privacy and cookies</a>'),
    ('aria-label="Aviso de cookies"', 'aria-label="Cookie notice"'),
    ('Este site não usa cookies de rastreamento nem de anúncios.', 'This site does not use tracking or advertising cookies.'),
    ('Ver privacidade e cookies', 'See privacy and cookies'),
    ('>Entendi</button>', '>Got it</button>'),
    # Textos trocados pelo JavaScript; as notas do manifesto são em português.
    ('"Copiado"', '"Copied"'),
    ('"Última versão oficial disponível no GitHub Releases."', '""'),
    ('"Consulte as notas da versão diretamente na página de Releases do GitHub."', '"See the release notes on the GitHub Releases page (in Portuguese)."'),
    ('"Disponível no SHA256SUMS.txt do Release"', '"Available in the release SHA256SUMS.txt"'),
    ('release.notes || "Notas na página de Releases do GitHub."', '"See the release notes on the GitHub Releases page (in Portuguese)."'),
    ('"Ver SHA256SUMS.txt no GitHub Releases"', '"See SHA256SUMS.txt on GitHub Releases"'),
    ('"Fonte: ', '"Source: '),
    ('"Baixar Grátis ("', '"Download Free ("'),
    ('"Baixar ZIP Oficial ("', '"Download Official ZIP ("'),
]

PRIVACY = [
    ('<html lang="pt-BR">', '<html lang="en">'),
    ('../favicon.svg', '../../favicon.svg'),
    ('href="../en/privacy/" hreflang="en" lang="en">English<', 'href="../../privacidade/" hreflang="pt-BR" lang="pt-BR">Português<'),
    ('Privacidade e cookies', 'Privacy and cookies'),
    ('Quais dados o site do Premiere Hub, o painel e a compra usam, e como pedir a exclusão.', 'What data the Premiere Hub site, panel and checkout use, and how to ask for deletion.'),
    ('Atualizado em 31 de dezembro de 2026.', 'Updated on December 31, 2026.'),
    ('Este site não usa cookies de rastreamento, de medição de visitas nem de anúncios. Seu navegador guarda apenas a informação de que você fechou o aviso de cookies. Para apagá-la, limpe os dados do site no navegador.', 'This site does not use tracking, analytics or advertising cookies. Your browser only stores the fact that you closed the cookie notice. To erase it, clear the site data in your browser.'),
    ('Se isso mudar, vamos pedir sua permissão antes, com a opção de recusar.', 'If this changes, we will ask for your permission first, with the option to refuse.'),
    ('Ao visitar o site', 'When you visit the site'),
    ('Alguns serviços recebem seu endereço IP e dados técnicos do navegador para entregar a página:', 'Some services receive your IP address and technical browser data in order to deliver the page:'),
    ('GitHub, que hospeda o site e os downloads.', 'GitHub, which hosts the site and the downloads.'),
    ('Google Fonts, que entrega as letras usadas na página.', 'Google Fonts, which delivers the fonts used on the page.'),
    ('Cloudflare, que informa qual é a versão mais recente do programa.', 'Cloudflare, which reports the latest version of the program.'),
    ('Google Tradutor, se você abrir o site em outros idiomas pelo link do rodapé.', 'Google Translate, if you open the site in other languages through the footer link.'),
    ('rel="canonical" href="https://gabrieltuliobr.github.io/portfolio/premiere-hub/privacidade/"', 'rel="canonical" href="https://gabrieltuliobr.github.io/portfolio/premiere-hub/en/privacy/"'),
    ('Ao usar o painel 1.1.7', 'When you use panel 1.1.7'),
    ('Vídeo e áudio são processados no seu computador. O painel usa a internet para verificar atualizações.', 'Video and audio are processed on your computer. The panel uses the internet to check for updates.'),
    ('Ao usar o Muca com a IA do plano (versão 2.0)', 'When you use Muca with the plan AI (version 2.0)'),
    ('O texto do seu pedido e o que as ferramentas leem da sequência para responder, como nomes de clipes ou trechos de legenda, passam pelo servidor do Hub, na Cloudflare, até uma empresa de inteligência artificial: Anthropic, Cloudflare, Groq, OpenRouter ou NVIDIA. Cada uma segue a própria política de privacidade.', 'The text of your request, and what the tools read from the sequence in order to answer, such as clip names or caption excerpts, go through the Hub server, on Cloudflare, to an artificial intelligence company: Anthropic, Cloudflare, Groq, OpenRouter or NVIDIA. Each one follows its own privacy policy.'),
    ('O nosso servidor não guarda esse texto: registra só a quantidade de ações usadas. Os arquivos de vídeo e áudio não são enviados.', 'Our server does not keep that text: it only records how many actions were used. Video and audio files are not sent.'),
    ('Não escreva senhas, documentos ou dados pessoais no pedido. Se preferir, use o modo local ou a sua própria chave de IA; com a chave própria, o texto vai direto para o provedor que você escolher.', 'Do not type passwords, ID numbers or personal data in your request. If you prefer, use the local mode or your own AI key; with your own key, the text goes straight to the provider you choose.'),
    ('Ao comprar', 'When you buy'),
    ('O pagamento é feito na Kiwify. Não recebemos o número do seu cartão. A Kiwify nos envia seu e-mail, o plano e a situação do pedido. Usamos esses dados para criar, enviar, renovar ou cancelar sua licença.', 'Payment is handled by Kiwify. We do not receive your card number. Kiwify sends us your email, your plan and the order status. We use this data to create, send, renew or cancel your license.'),
    ('As licenças ficam guardadas na Cloudflare, e o envio do e-mail é feito pela Brevo ou pela Resend.', 'Licenses are stored on Cloudflare, and emails are sent through Brevo or Resend.'),
    ('Seus direitos', 'Your rights'),
    ('Você pode pedir para ver, corrigir ou apagar seus dados. Alguns registros da compra podem ser mantidos quando a lei exigir.', 'You can ask to see, correct or delete your data. Some purchase records may be kept when the law requires it.'),
    ('Responsável: Gabriel Túlio. Contato:', 'Data controller: Gabriel Túlio. Contact:'),
]

# Nomes próprios e termos que ficam em português de propósito.
KEEP = r'Gabriel Túlio|Jaboatão dos Guararapes|Bézier|Conta & Licença|Versão em português|Português'
PORTUGUESE = r'[ãõçáéíóúâêôà]|\b(de|da|dos|das|não|para|com|você|seu|sua|ou|uma|que|por|mês|baixar|grátis|ver)\b'


def translate(source, target, pairs):
    text = (HERE / source).read_text(encoding='utf-8')
    for pt, en in pairs:
        if pt not in text:
            raise SystemExit(f'{source}: texto não encontrado, atualize traduzir.py: {pt!r}')
        text = text.replace(pt, en)
    # Procura português só no que a pessoa lê: texto, atributos e frases do JavaScript.
    seen = re.sub(r'<!--.*?-->|<style>.*?</style>|^\s*//.*?$', ' ', text, flags=re.S | re.M)
    seen += '\n'.join(re.findall(r'(?:content|title|aria-label|placeholder)="([^"]*)"', seen))
    seen = re.sub(KEEP, ' ', html.unescape(re.sub(r'<[^>]+>', ' ', seen)))
    left = [line.strip() for line in seen.splitlines() if re.search(PORTUGUESE, line.replace('.com', ''), re.I)]
    if left:
        raise SystemExit(f'{target}: sobrou português:\n' + '\n'.join(left))
    (HERE / target).parent.mkdir(parents=True, exist_ok=True)
    (HERE / target).write_text(text, encoding='utf-8', newline='\r\n')
    print('ok', target)


translate('index.html', 'en/index.html', HOME)
translate('privacidade/index.html', 'en/privacy/index.html', PRIVACY)
