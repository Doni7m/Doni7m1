# -*- coding: utf-8 -*-
"""Conteúdo da semana 30/11 a 06/12/2026 (14 posts): 7 carrosséis (A) + 7 imagens únicas (B)."""
from content_w42 import norm, tags30

POSTS = []


def car(date, ph, theme, slides, prefix, caption, tags, off, ref):
    POSTS.append(dict(date=date, slot="A", kind="carousel", philosopher=ph, theme=theme, slides=slides,
                      scenes=[f"{prefix}a{i}" for i in range(1, 8)], caption=caption, hashtags=tags30(tags, off), ref=ref))


def single(date, ph, theme, text, sub, scene, caption, tags, off, ref):
    t = [x for x in tags30(tags, off) if x != "#CarrosselReflexivo"]
    for extra in ("#ImagemEReflexao", "#PausaDoDia"):
        if len(t) < 30 and extra not in t:
            t.append(extra)
    POSTS.append(dict(date=date, slot="B", kind="single", philosopher=ph, theme=theme, slides=[(text, sub)],
                      scenes=[scene], caption=caption, hashtags=t, ref=ref))


def R(filo, obra, link, base, nota="reflexão autoral inspirada na ideia; sem aspas e sem citação literal"):
    return (f"Filósofo: {filo}.\nObra: {obra}\nFonte consultada: {link}\n"
            f"O que a fonte sustenta: {base}\nNatureza do texto: {nota}.")


# ========================= SEGUNDA 30/11 — du Châtelet: gostos próprios =========================
car("2026-11-30", "Émilie du Châtelet", "ter gostos próprios", [
    ("O que ainda desperta a sua curiosidade?", None),
    ("A semana começa e tudo vira obrigação: horários, recados, contas. Aquilo de que você gostava fica para um dia que não chega.", None),
    ("Um gosto abandonado não faz barulho. Aos poucos, os dias ficam parecidos e a gente nem lembra do que sentia falta.", None),
    ("Émilie du Châtelet incluiu entre as condições da felicidade ter gostos e paixões. E via no estudo uma alegria que depende pouco dos outros.", "Uma reflexão inspirada em Émilie du Châtelet"),
    ("Separe vinte minutos para algo sem utilidade imediata: um idioma, um desenho, o nome das plantas do caminho.", None),
    ("Há fases em que sobra pouco fôlego, e isso não é falha sua. O gosto pode esperar, desde que você lembre que ele existe.", None),
    ("Uma curiosidade pequena já acende uma janela no meio da semana.", "Salve para lembrar do que você gosta."),
], "t30",
    """Entre o que precisa ser feito, onde fica aquilo que você gosta de fazer?

Émilie du Châtelet, filósofa e cientista francesa do século XVIII, escreveu um Discurso sobre a felicidade. Nele, ter gostos e paixões aparece entre as condições para ser feliz, e o estudo ganha um lugar especial por depender pouco dos outros. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Vinte minutos de curiosidade já mudam o tom de um dia. E se a falta de vontade durar e pesar, conversar com alguém de confiança ou com um profissional também é cuidado.

Qual gosto seu está esperando por você?

Salve para lembrar dele e envie a quem vive aprendendo coisas novas.

Reflexão autoral inspirada em Émilie du Châtelet, Discurso sobre a felicidade.

@doni7m""",
    ["#EmilieDuChatelet", "#DiscursoSobreAFelicidade", "#Curiosidade", "#GostoDeAprender", "#Felicidade", "#MulheresNaFilosofia",
     "#Iluminismo", "#SegundaFeira", "#BoaSemana", "#Estudo"], 0,
    R("Émilie du Châtelet (1706-1749)", "Discours sur le bonheur (Discurso sobre a felicidade).",
      "https://fr.wikisource.org/wiki/R%C3%A9flexions_sur_le_Bonheur",
      "gostos e paixões entre as condições da felicidade; o amor ao estudo faz a felicidade depender menos dos outros."))

single("2026-11-30", "Baltasar Gracián", "saber esperar",
       "Esperar também é fazer: há decisões que só amadurecem quando a pressa sai da sala.",
       "Uma reflexão inspirada em Baltasar Gracián", "t30b",
       """Nem toda resposta precisa sair hoje.

Baltasar Gracián, pensador espanhol do século XVII, dedica o aforismo 55 do Oráculo manual ao "homem de espera": alguém que não se deixa levar pela pressa nem pela paixão. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Dormir sobre um assunto pode ser uma forma de respeito: por você e por quem vai ouvir a resposta.

Que decisão merece mais um dia?

Salve para reler antes de responder no impulso.

Frase autoral inspirada em Gracián; não é citação literal.

@doni7m""",
       ["#BaltasarGracian", "#OraculoManual", "#Prudencia", "#Paciencia", "#SaberEsperar", "#FilosofiaEspanhola",
        "#SegundaFeira", "#BoaNoite", "#Decisoes", "#SemPressa"], 3,
       R("Baltasar Gracián (1601-1658)", "Oráculo manual y arte de prudencia (1647), aforismo 55, «Hombre de espera».",
         "https://www.textos.info/baltasar-gracian/el-arte-de-la-prudencia/pdf",
         "aforismo 55 descreve quem não se apressa nem se deixa arrastar pela paixão; a espera prudente amadurece as decisões.",
         "frase autoral inspirada na ideia; não é citação literal"))

# ========================= TERÇA 01/12 — Frankfurt: o que importa para você =========================
car("2026-12-01", "Harry Frankfurt", "o que você cuida de verdade", [
    ("Do que você cuida, mesmo quando ninguém cobra?", None),
    ("Dezembro chega com listas: presentes, prazos, encontros. No meio delas, nem sempre dá para saber o que é seu e o que é costume.", None),
    ("Quando tudo parece importante, a atenção se divide em pedaços tão pequenos que nada recebe cuidado inteiro.", None),
    ("Harry Frankfurt pensava que aquilo com que nos importamos ajuda a formar quem somos. E nem sempre escolhemos isso por pura vontade.", "Uma reflexão inspirada em Harry Frankfurt"),
    ("Olhe para a última semana. Onde foram seu tempo e seu pensamento sem que ninguém mandasse? Anote três coisas.", None),
    ("Parte do tempo vai para o necessário, e isso é real. O que você descobrir não precisa mudar tudo, só ganhar um lugar.", None),
    ("O que importa costuma aparecer nos gestos que você repete com carinho.", "Salve para refazer a lista no fim do mês."),
], "t01",
    """Dezembro mistura tantas prioridades que vale perguntar quais são realmente suas.

Harry Frankfurt, filósofo norte-americano, escreveu o ensaio A importância daquilo com que nos importamos. Para ele, cuidar de algo é um investimento duradouro que molda a vontade, e nem sempre é escolha deliberada. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Anotar onde foram o tempo e o pensamento pode revelar afetos que a pressa esconde.

Com o que você se importa mais do que imaginava?

Salve para reler no fim do mês e envie a quem anda tentando abraçar tudo.

Reflexão autoral inspirada em Harry Frankfurt, The Importance of What We Care About.

@doni7m""",
    ["#HarryFrankfurt", "#OQueImporta", "#Prioridades", "#Cuidado", "#FilosofiaContemporanea", "#Valores",
     "#TercaFeira", "#Dezembro", "#NovoMes", "#Atencao"], 1,
    R("Harry G. Frankfurt (1929-2023)", "«The Importance of What We Care About» (ensaio; coletânea homônima).",
      "https://www.lesswrong.com/posts/e2fDabrdgrLDzA47q/book-review-the-importance-of-what-we-care-about-harry-g",
      "fonte secundária (resenha capítulo a capítulo): cuidar é investimento duradouro, nem sempre voluntário, e molda a vontade. O livro original não foi lido."))

single("2026-12-01", "Yoshida Kenkō", "beleza no que é incompleto",
       "A lua entre nuvens também é lua. Nem tudo precisa estar completo para ser bonito.",
       "Uma reflexão inspirada em Yoshida Kenkō", "t01b",
       """Há uma beleza que não espera o céu limpo.

Yoshida Kenkō, monge e escritor japonês do século XIV, pergunta nos Ensaios ociosos se devemos olhar as flores só no auge e a lua só sem nuvens, e encontra encanto também no antes e no depois. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Vale para um dia nublado, um plano pela metade ou um ano que não saiu como o esperado.

O que está incompleto e ainda assim é bonito na sua vida?

Salve para lembrar de olhar de novo.

Frase autoral inspirada em Kenkō; não é citação literal.

@doni7m""",
       ["#YoshidaKenko", "#Tsurezuregusa", "#EnsaiosOciosos", "#Impermanencia", "#BelezaImperfeita", "#CulturaJaponesa",
        "#TercaFeira", "#BoaNoite", "#Lua", "#Contemplacao"], 4,
       R("Yoshida Kenkō (c. 1283-c. 1350)", "Tsurezuregusa (Ensaios ociosos), trecho sobre flores em plena floração e lua sem nuvens.",
         "https://www.columbia.edu/itc/eacp/japanworks/at/kenko/eii02.html",
         "questiona apreciar só o auge; a saudade da lua na chuva e a primavera que passa comovem ainda mais.",
         "frase autoral inspirada na ideia; não é citação literal"))

# ========================= QUARTA 02/12 — Hans Jonas: cuidar do frágil =========================
car("2026-12-02", "Hans Jonas", "responsabilidade pelo que é frágil", [
    ("O que depende hoje do seu cuidado?", None),
    ("Uma planta na janela, um parente mais velho, uma criança, um bicho. Coisas que não fazem discurso, só esperam.", None),
    ("Cuidar cansa, porque o que é frágil não marca hora. E nem sempre alguém vê o esforço de quem cuida.", None),
    ("Hans Jonas viu no recém-nascido um modelo de responsabilidade: sua fragilidade já é um pedido. Daí pensou o cuidado com toda a vida.", "Uma reflexão inspirada em Hans Jonas"),
    ("Escolha um cuidado concreto para hoje: regar, ligar, consertar, separar o lixo. Pequeno e feito por inteiro.", None),
    ("Quem cuida também é frágil. Pedir revezamento e aceitar ajuda faz parte da responsabilidade, não é desistir dela.", None),
    ("O futuro começa nas mãos que protegem algo pequeno agora.", "Envie a quem cuida de alguém."),
], "t02",
    """Muito do que é precioso não consegue pedir em voz alta.

Hans Jonas, filósofo alemão, em O princípio responsabilidade, toma o recém-nascido como modelo: a própria fragilidade dele nos convoca. A partir daí, pensa o cuidado com a vida, a natureza e as gerações futuras. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Um cuidado concreto por dia já é bastante. E quem cuida também precisa de descanso: dividir o peso e procurar ajuda é parte do cuidado.

Quem ou o que depende de você hoje? E quem cuida de você?

Salve para lembrar dos dois e envie a quem cuida de alguém.

Reflexão autoral inspirada em Hans Jonas, O princípio responsabilidade.

@doni7m""",
    ["#HansJonas", "#PrincipioResponsabilidade", "#Responsabilidade", "#CuidarDeQuemCuida", "#Cuidadores", "#Etica",
     "#FuturasGeracoes", "#QuartaFeira", "#Natureza", "#Cuidado"], 2,
    R("Hans Jonas (1903-1993)", "O princípio responsabilidade (1979).",
      "https://humansandnature.org/?p=11140",
      "fonte secundária (resenha): o apelo do recém-nascido por cuidado é base da responsabilidade e modelo para o cuidado com toda a vida. O livro original não foi lido."))

single("2026-12-02", "Albert Schweitzer", "reverência pela vida",
       "Uma folha, um inseto, uma pessoa cansada: toda vida pede um pouco de delicadeza.",
       "Uma reflexão inspirada em Albert Schweitzer", "t02b",
       """A delicadeza começa no que quase passa despercebido.

Albert Schweitzer, médico, músico e filósofo, resumiu sua ética na expressão reverência pela vida: reconhecer que somos vida que quer viver, no meio de outras vidas que também querem. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Delicadeza não é perfeição. É desviar o passo quando dá, e ser gentil também consigo.

Onde cabe um gesto delicado no seu dia?

Salve para lembrar desse gesto.

Frase autoral inspirada em Schweitzer; não é citação literal.

@doni7m""",
       ["#AlbertSchweitzer", "#ReverenciaPelaVida", "#Delicadeza", "#Etica", "#RespeitoPelaVida", "#Natureza",
        "#QuartaFeira", "#BoaNoite", "#Compaixao", "#VidaQueQuerViver"], 5,
       R("Albert Schweitzer (1875-1965)", "Ética da reverência pela vida (Kultur und Ethik, 1923, e textos posteriores).",
         "https://en.wikipedia.org/wiki/Reverence_for_Life",
         "somos vida que quer viver em meio a vida que quer viver; responsabilidade com tudo o que vive.",
         "frase autoral inspirada na ideia; não é citação literal"))

# ========================= QUINTA 03/12 — Hartmut Rosa: ressonância =========================
car("2026-12-03", "Hartmut Rosa", "quando o mundo volta a responder", [
    ("Quando foi que algo tocou você sem aviso?", None),
    ("Uma música no ônibus, o cheiro de chuva, uma frase de um desconhecido. Por um instante, o dia deixa de ser só tarefa.", None),
    ("Em outras horas, tudo passa e nada chega. A paisagem está lá, as pessoas também, e parece haver um vidro no meio.", None),
    ("Hartmut Rosa chama de ressonância uma relação em que o mundo nos toca e nós respondemos. Ela não se fabrica sob comando.", "Uma reflexão inspirada em Hartmut Rosa"),
    ("Não dá para obrigar. Dá para abrir espaço: caminhar sem fones, ouvir uma faixa inteira, olhar o mar sem fotografar.", None),
    ("Se o vidro persiste há muito tempo, não carregue isso sozinho. Falar com alguém de confiança ou um profissional é cuidado.", None),
    ("O que responde a você merece alguns minutos sem pressa.", "Salve para uma caminhada sem fones."),
], "t03",
    """Há dias em que o mundo parece responder, e dias em que parece distante.

Hartmut Rosa, sociólogo e filósofo alemão, chama de ressonância uma relação de resposta: algo nos toca, respondemos, e ambos mudam um pouco. Para ele, isso não pode ser produzido sob comando, e tentar controlar demais atrapalha. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Abrir espaço é o que está ao alcance. E se a distância durar, procurar companhia ou ajuda profissional também é cuidado.

O que tocou você ultimamente?

Salve para voltar a isso e envie a quem anda no automático.

Reflexão autoral inspirada em Hartmut Rosa, Ressonância.

@doni7m""",
    ["#HartmutRosa", "#Ressonancia", "#Conexao", "#Desacelerar", "#Aceleracao", "#SociologiaEFilosofia",
     "#QuintaFeira", "#Musica", "#Caminhada", "#Escuta"], 3,
    R("Hartmut Rosa (n. 1965)", "Resonanz (2016); em inglês, Resonance: A Sociology of Our Relationship to the World.",
      "https://en.wikipedia.org/wiki/Resonance_(sociology)",
      "fonte secundária: ressonância é relação de resposta mútua; não pode ser produzida sistematicamente, e o controle a inibe."))

single("2026-12-03", "Mary Wollstonecraft", "pensar com a própria cabeça",
       "Ouvir conselhos ajuda. Mas o seu entendimento também precisa de espaço para caminhar.",
       "Uma reflexão inspirada em Mary Wollstonecraft", "t03b",
       """Entre tantas opiniões, a sua ainda tem vez?

Mary Wollstonecraft, filósofa inglesa do século XVIII, defendeu em Reivindicação dos direitos da mulher uma educação que exercite o entendimento, para que cada pessoa alcance a virtude pelo uso da própria razão. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Pensar por si não é pensar só: é ouvir, comparar e então concluir.

Em que assunto você quer formar a sua própria opinião?

Salve para lembrar de dar tempo a ela.

Frase autoral inspirada em Wollstonecraft; não é citação literal.

@doni7m""",
       ["#MaryWollstonecraft", "#ReivindicacaoDosDireitosDaMulher", "#PensarPorSi", "#Educacao", "#Razao",
        "#MulheresNaFilosofia", "#QuintaFeira", "#BoaNoite", "#Autonomia", "#Entendimento"], 6,
       R("Mary Wollstonecraft (1759-1797)", "A Vindication of the Rights of Woman (1792), cap. 2.",
         "https://www.marxists.org/reference/archive/wollstonecraft-mary/1792/vindication-rights-woman/ch02.htm",
         "a melhor educação exercita o entendimento; a virtude deve resultar do exercício da própria razão.",
         "frase autoral inspirada na ideia; não é citação literal"))

# ========================= SEXTA 04/12 — Appiah: conversar com o diferente =========================
car("2026-12-04", "Kwame Anthony Appiah", "conversar com quem é diferente", [
    ("Dá para conviver sem concordar em tudo?", None),
    ("Outro sotaque, outro costume, outro jeito de dar bom-dia. Quem mudou de terra conhece o susto das primeiras conversas.", None),
    ("É tentador falar só com quem se parece conosco. É confortável, mas o bairro inteiro continua sendo estranho.", None),
    ("Kwame Anthony Appiah sugere que a conversa entre diferentes não precisa terminar em acordo. Já vale se ajudar um a se acostumar ao outro.", "Uma reflexão inspirada em Appiah"),
    ("Pergunte a um vizinho ou colega como se prepara um prato da terra dele. E conte o da sua.", None),
    ("Conviver tem limites: respeito é condição. Se a solidão apertar, procurar um grupo, um amigo ou ajuda também é cuidado.", None),
    ("Muita vizinhança começa com uma pergunta simples feita com interesse.", "Envie a quem acolheu você."),
], "t04",
    """Conviver não exige pensar igual.

Kwame Anthony Appiah, filósofo de origem britânica e ganesa, em Cosmopolitismo: ética num mundo de estranhos, defende a conversa entre pessoas diferentes mesmo sem consenso, porque ela ajuda umas a se acostumarem com as outras. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Uma receita, uma palavra nova, uma festa do lugar: tudo isso abre conversa. E se estar longe de casa pesar, procurar companhia ou ajuda também é cuidado.

Que conversa fez você se sentir menos estrangeiro?

Salve para puxar a próxima e envie a quem acolheu você.

Reflexão autoral inspirada em Kwame Anthony Appiah, Cosmopolitanism.

@doni7m""",
    ["#KwameAnthonyAppiah", "#Cosmopolitismo", "#Convivencia", "#VidaDeImigrante", "#Imigrantes", "#Diversidade",
     "#Vizinhanca", "#SextaFeira", "#BoaSextaFeira", "#Dialogo"], 0,
    R("Kwame Anthony Appiah (n. 1954)", "Cosmopolitanism: Ethics in a World of Strangers (2006).",
      "https://sive.rs/book/Cosmopolitanism",
      "fonte secundária (notas de leitura): a conversa não precisa levar a consenso; basta ajudar as pessoas a se acostumarem umas às outras. O livro original não foi lido."))

single("2026-12-04", "Friedrich Schiller", "brincar",
       "Brincar não é perder tempo: é um jeito de voltar a ser inteiro.",
       "Uma reflexão inspirada em Friedrich Schiller", "t04b",
       """Quando foi a última vez que você fez algo só pela graça de fazer?

Friedrich Schiller, poeta e filósofo alemão, defende na 15ª das Cartas sobre a educação estética que o ser humano é plenamente humano quando joga, no encontro entre sensibilidade e razão. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Pode ser um jogo de cartas, uma dança na cozinha ou um desenho torto.

Qual brincadeira cabe no seu fim de semana?

Salve para lembrar de brincar.

Frase autoral inspirada em Schiller; não é citação literal.

@doni7m""",
       ["#Schiller", "#EducacaoEstetica", "#Brincar", "#Ludico", "#FilosofiaAlema", "#Leveza",
        "#SextaFeira", "#BoaSextaFeira", "#FimDeSemana", "#Alegria"], 7,
       R("Friedrich Schiller (1759-1805)", "Cartas sobre a educação estética do ser humano (1795), carta XV.",
         "https://monadnock.net/schiller/letter-15.html",
         "o ser humano só é completamente humano quando joga.",
         "frase autoral inspirada na ideia; não é citação literal"))

# ========================= SÁBADO 05/12 — Susan Wolf: sentido =========================
car("2026-12-05", "Susan Wolf", "sentido: gostar do que vale a pena", [
    ("O que faz um sábado parecer que valeu?", None),
    ("Dá para descansar, resolver pendências, rolar a tela. E ainda assim ficar a sensação de que faltou alguma coisa.", None),
    ("Prazer ajuda, utilidade também. Só que nenhum dos dois, sozinho, garante que algo tenha sentido para você.", None),
    ("Susan Wolf liga o sentido a amar o que merece ser amado e se envolver com isso de forma ativa.", "Uma reflexão inspirada em Susan Wolf"),
    ("Dedique uma hora a algo que atraia você e faça bem além de você: cozinhar para alguém, plantar, ensaiar, ajudar.", None),
    ("Nem toda hora precisa ter grande sentido. Dormir, rir à toa e não fazer nada também cabem numa boa vida.", None),
    ("O sentido costuma chegar quando as mãos se ocupam de algo querido.", "Salve para planejar a sua hora."),
], "t05",
    """Um dia cheio e um dia com sentido nem sempre são o mesmo dia.

Susan Wolf, filósofa norte-americana, em Meaning in Life and Why It Matters, propõe que o sentido vem de amar coisas dignas de amor e engajar-se ativamente com elas: o interesse de quem faz encontra o valor do que é feito. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Cozinhar para alguém, cuidar de um canteiro, aprender uma música: o tamanho não é o principal.

Qual atividade faz você sentir que o dia valeu?

Salve para planejar a próxima e envie a quem topa fazer junto.

Reflexão autoral inspirada em Susan Wolf, Meaning in Life and Why It Matters.

@doni7m""",
    ["#SusanWolf", "#SentidoDaVida", "#Proposito", "#FazerComAsMaos", "#ArtesanatoDaMadeira", "#FilosofiaContemporanea",
     "#Sabado", "#BomFimDeSemana", "#Dedicacao", "#MulheresNaFilosofia"], 1,
    R("Susan Wolf (n. 1952)", "Meaning in Life and Why It Matters (2010).",
      "https://personal.lse.ac.uk/ROBERT49/teaching/ph103/pdf/WolfSusanne_2010_Meaning-in-Life-and-Why-It-Matters.pdf",
      "sentido vem de amar objetos dignos de amor e engajar-se ativamente com eles (lida a parte inicial do texto)."))

single("2026-12-05", "Ibn Tufayl", "aprender observando",
       "Olhe uma coisa pequena por mais tempo que o costume. Ela sempre tem algo a ensinar.",
       "Uma reflexão inspirada em Ibn Tufayl", "t05b",
       """Uma poça deixada pela maré pode ocupar uma tarde inteira.

Ibn Tufayl, filósofo andaluz do século XII, escreveu Hayy ibn Yaqdhan, a história de alguém que cresce sozinho numa ilha e aprende observando a natureza e refletindo. A frase da imagem é uma reflexão autoral inspirada nessa história, e não uma citação.

Numa ilha como a Madeira, não falta o que observar. Em qualquer lugar também não.

O que você observou com calma esta semana?

Salve para lembrar de olhar mais um pouco.

Frase autoral inspirada em Ibn Tufayl; não é citação literal.

@doni7m""",
       ["#IbnTufayl", "#HayyIbnYaqdhan", "#FilosofiaIslamica", "#AlAndalus", "#Observacao", "#Natureza",
        "#Sabado", "#BomFimDeSemana", "#Curiosidade", "#Ilha"], 2,
       R("Ibn Tufayl (c. 1105-1185)", "Hayy ibn Yaqdhan.",
         "https://en.wikipedia.org/wiki/Hayy_ibn_Yaqdhan",
         "fonte secundária: criado sozinho numa ilha, Hayy aprende observando a natureza e raciocinando.",
         "frase autoral inspirada na obra; não é citação literal"))

# ========================= DOMINGO 06/12 — Royce: lealdade =========================
car("2026-12-06", "Josiah Royce", "lealdade ao que dá direção", [
    ("A que você se mantém fiel?", None),
    ("Aos domingos, entre uma ligação para casa e a semana que vem, aparece a pergunta: para onde vai tanto esforço?", None),
    ("Sem um fio que ligue os dias, cada pedido puxa para um lado, e a gente termina cansado de ir a todos.", None),
    ("Josiah Royce via na lealdade a uma causa escolhida um modo de dar forma à vida. A boa causa fortalece também a lealdade dos outros.", "Uma reflexão inspirada em Josiah Royce"),
    ("Pense num compromisso que você assumiria de novo: uma pessoa, um grupo, um ofício. Faça hoje um gesto por ele.", None),
    ("Ser leal não é aguentar o que machuca. Rever um compromisso e pedir ajuda para isso também pode ser um ato de cuidado.", None),
    ("O que é escolhido de novo, dia após dia, vira um norte.", "Salve para reler antes da semana."),
], "t06",
    """Há compromissos que cansam e compromissos que dão direção.

Josiah Royce, filósofo norte-americano, em A filosofia da lealdade (1908), pensa a lealdade como devoção a uma causa que a pessoa escolhe e serve. Para ele, uma boa causa é a que também favorece a lealdade dos outros. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Um gesto pelo que você escolheria de novo já conta. E nenhuma lealdade pede que você aguente o que faz mal: conversar com alguém de confiança ou um profissional também é cuidado.

Que compromisso você escolheria outra vez?

Salve para reler antes da semana e envie a quem caminha ao seu lado.

Reflexão autoral inspirada em Josiah Royce, The Philosophy of Loyalty.

@doni7m""",
    ["#JosiahRoyce", "#Lealdade", "#FilosofiaDaLealdade", "#Compromisso", "#Direcao", "#FilosofiaAmericana",
     "#Domingo", "#DomingoDeReflexao", "#Proposito", "#Parceria"], 2,
    R("Josiah Royce (1855-1916)", "The Philosophy of Loyalty (1908).",
      "https://iep.utm.edu/roycejos/",
      "fonte secundária (IEP): escolher uma causa e servi-la; boa causa é a que favorece a lealdade dos outros (loyalty to loyalty)."))

single("2026-12-06", "George Santayana", "as estações",
       "Cada estação tem a sua graça. Quem olha uma de cada vez não precisa segurar a anterior.",
       "Uma reflexão inspirada em George Santayana", "t06b",
       """O outono não precisa pedir desculpas por não ser primavera.

George Santayana, filósofo nascido na Espanha e formado nos Estados Unidos, observa em A vida da razão (volume sobre a arte) que interessar-se pelas estações que mudam é um estado de espírito mais feliz do que viver preso à primavera. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Dá para sentir saudade de uma fase e ainda assim reparar no que a atual oferece. Se a saudade pesar, procurar companhia ou ajuda também é cuidado.

O que esta estação tem de bom?

Salve para lembrar de reparar.

Frase autoral inspirada em Santayana; não é citação literal.

@doni7m""",
       ["#Santayana", "#GeorgeSantayana", "#AVidaDaRazao", "#Estacoes", "#Mudanca", "#Dezembro",
        "#Domingo", "#DomingoDeReflexao", "#Outono", "#Gratidao"], 8,
       R("George Santayana (1863-1952)", "The Life of Reason, vol. 4, Reason in Art, cap. 9 («Justification of Art»).",
         "https://wist.info/santayana-george/3432",
         "interessar-se pela mudança das estações é estado de espírito mais feliz que estar irremediavelmente apaixonado pela primavera.",
         "paráfrase na legenda e frase autoral na imagem; sem citação literal"))
