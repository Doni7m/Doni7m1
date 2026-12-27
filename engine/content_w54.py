# -*- coding: utf-8 -*-
"""Conteúdo da semana 28/12/2026 a 03/01/2027 (14 posts): 7 carrosséis (A) + 7 imagens únicas (B)."""
from content_w42 import norm, tags30
from content_w50 import car as _car, single as _single, R
import content_w50 as W

POSTS = W.POSTS
POSTS.clear()


def car(date, ph, theme, slides, prefix, body, tags, off, ref):
    _car(date, ph, theme, slides, prefix, body.strip() + "\n\n@doni7m", tags, off, ref)


def single(date, ph, theme, text, scene, body, tags, off, ref):
    _single(date, ph, theme, text, f"Uma reflexão inspirada em {ph}", scene, body.strip() + "\n\n@doni7m", tags, off, ref)


# ===== SEG 28/12 — Edith Stein: empatia
car("2026-12-28", "Edith Stein", "entender o outro", [
    ("Dá para entender alguém sem concordar com tudo?", None),
    ("A amiga conta o problema e a gente já oferece uma solução. Ela só queria que alguém visse o tamanho daquilo.", None),
    ("Entender o outro não é adivinhar. É aceitar que existe ali uma vida inteira que não cabe na nossa pressa.", None),
    ("Edith Stein dedicou sua tese de 1916 à empatia: o modo como percebemos que há outra pessoa vivendo por dentro.", "Uma reflexão inspirada em Edith Stein"),
    ("Pergunte “como foi para você?” e espere a resposta inteira, sem completar a frase por ela.", None),
    ("Empatia cansa quando vira obrigação de carregar tudo. Dá para estar presente e, ainda assim, ter o seu espaço.", None),
    ("Escutar bem já é uma forma de companhia.", "Salve para lembrar."),
], "y28", """
Há conversas em que o outro só precisa de alguém que enxergue o que ele está sentindo.

Edith Stein, filósofa alemã do século XX, escreveu sua tese de doutorado sobre o problema da empatia (1916; parte publicada em 1917). Este carrossel é uma reflexão inspirada nesse tema, e não uma citação literal.

Se você anda carregando a dor dos outros além do que aguenta, dividir esse peso com alguém de confiança ou com um profissional também é cuidado.

Quem ouviu você até o fim, sem apressar?

Salve para reler e envie a quem sabe escutar.

Reflexão autoral inspirada em Edith Stein, tese sobre a empatia (1916).
""", ["#EdithStein", "#Empatia", "#Escuta", "#Fenomenologia", "#MulheresNaFilosofia", "#FilosofiaAlema", "#SegundaFeira", "#BoaSemana", "#Relacoes", "#OuvirDeVerdade"], 0,
    R("Edith Stein (1891-1942)", "Tese sobre a empatia (Das Einfühlungsproblem..., 1916; parte publicada como Zum Problem der Einfühlung, 1917).",
      "https://plato.stanford.edu/entries/stein/",
      "a SEP informa que ela concluiu em 1916 a tese sobre o problema da empatia e que parte foi publicada em 1917; a ligação com a escuta cotidiana é interpretação autoral."))

single("2026-12-28", "G. E. M. Anscombe", "perguntar por quê",
       "Antes de repetir um hábito, pergunte com gentileza: por que estou fazendo isso?", "y28b", """
Tem coisa que a gente faz no automático há tanto tempo que nem lembra o motivo.

Elizabeth Anscombe, filósofa britânica, deu à pergunta “Por quê?” um papel central em Intention (1957) para entender as ações feitas com intenção. A frase da imagem é uma reflexão autoral inspirada nessa pergunta.

Qual hábito seu merece um “por quê?” sem culpa, só por curiosidade?

Salve e envie a quem está reorganizando a rotina.

Frase autoral inspirada em G. E. M. Anscombe; não é citação literal.
""", ["#Anscombe", "#PorQue", "#Intencao", "#Habitos", "#FilosofiaDaAcao", "#FilosofiaBritanica", "#SegundaFeira", "#BoaNoite", "#Rotina", "#Curiosidade"], 4,
       R("G. E. M. Anscombe (1919-2001)", "Intention (1957).",
         "https://plato.stanford.edu/entries/intention/",
         "a SEP (verbete Intention) discute a posição de Anscombe sobre a pergunta “Why?” em relação à ação intencional, citando a 2ª edição (1963); a aplicação a hábitos é interpretação autoral."))

# ===== TER 29/12 — Charles Taylor: reconhecimento
car("2026-12-29", "Charles Taylor", "ser reconhecido", [
    ("Ser visto também é uma necessidade, e não vaidade.", None),
    ("No trabalho, em casa, entre amigos: a gente faz muita coisa que ninguém comenta. E isso pesa, mesmo quando ninguém percebe.", None),
    ("Quando ninguém reconhece o que somos, vamos duvidando de nós. Sem notar, passamos a pedir cada vez menos.", None),
    ("Charles Taylor, em A política do reconhecimento (1992), trata o reconhecimento como uma necessidade humana vital.", "Uma reflexão inspirada em Charles Taylor"),
    ("Reconheça alguém hoje: diga o que você viu de bom no trabalho dela, com um exemplo concreto.", None),
    ("E reconheça a si mesmo: anote três coisas que você sustentou nesta semana, inclusive as discretas.", None),
    ("Ser visto muda o peso do dia. E você pode ser quem vê.", "Envie a quem merece ouvir isso."),
], "y29", """
Muita gente passa o dia inteiro cuidando de tudo e não ouve um “obrigado” sequer.

Charles Taylor, filósofo canadense, escreveu A política do reconhecimento (1992), em que o reconhecimento aparece como uma necessidade humana vital, segundo o verbete da Stanford Encyclopedia. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se faltar quem veja você, procurar companhia ou ajuda também é cuidado.

Quem merece ouvir de você, hoje, “eu vi o que você fez”?

Salve para reler e envie a essa pessoa.

Reflexão autoral inspirada em Charles Taylor, A política do reconhecimento.
""", ["#CharlesTaylor", "#Reconhecimento", "#SerVisto", "#Gratidao", "#FilosofiaContemporanea", "#Valorizar", "#TercaFeira", "#BoaSemana", "#Relacoes", "#Pertencimento"], 0,
    R("Charles Taylor (n. 1931)", "The Politics of Recognition (1992).",
      "https://plato.stanford.edu/entries/recognition/",
      "a SEP (verbete Recognition) diz que o reconhecimento constitui uma “necessidade humana vital” (Taylor 1992, p. 26) e, em geral, que o desrespeito prejudica a relação da pessoa consigo; a aplicação ao cotidiano é interpretação autoral."))

single("2026-12-29", "Thomas Reid", "confiar no que se percebe",
       "Começar confiando no que você percebe também é um método, e não ingenuidade.", "y29b", """
Duvidar de tudo o tempo todo cansa, e quase ninguém vive assim.

Thomas Reid, filósofo escocês do século XVIII, defendeu em Inquiry into the Human Mind (1764) e Essays on the Intellectual Powers of Man (1785) princípios de senso comum, entre eles o de que as coisas que percebemos com clareza pelos sentidos existem e são como as percebemos. A frase da imagem é uma reflexão autoral inspirada nessa ideia.

Se a dúvida constante estiver pesando demais, conversar com alguém de confiança ou com um profissional também é cuidado.

Em que você já confia e nunca deu a si mesmo o crédito?

Salve e envie a quem duvida demais de si.

Frase autoral inspirada em Thomas Reid; não é citação literal.
""", ["#ThomasReid", "#SensoComum", "#Confianca", "#FilosofiaEscocesa", "#Percepcao", "#PensarComCalma", "#TercaFeira", "#BoaNoite", "#ConfiarEmSi", "#Duvida"], 4,
       R("Thomas Reid (1710-1796)", "An Inquiry into the Human Mind on the Principles of Common Sense (1764); Essays on the Intellectual Powers of Man (1785).",
         "https://plato.stanford.edu/entries/reid/",
         "a SEP cita o princípio de que as coisas que percebemos distintamente pelos sentidos existem e são como as percebemos (EIP 6.5) e que a razão não é o único juiz da verdade (IHM 6.20); a aplicação ao cotidiano é interpretação autoral."))

# ===== QUA 30/12 — al-Ghazali: dúvida
car("2026-12-30", "al-Ghazali", "dúvida que não se resolve discutindo", [
    ("Nem toda dúvida se resolve discutindo consigo mesmo.", None),
    ("Você repassa os argumentos, pesa prós e contras, e a mesma pergunta volta no fim da noite.", None),
    ("Insistir em provar tudo antes de seguir pode virar um beco. A cabeça gira e a vida fica parada.", None),
    ("Al-Ghazali, pensador do século XI, relatou em O libertador do erro uma fase de dúvida intensa. Disse que a saída não veio de uma prova.", "Uma reflexão inspirada em al-Ghazali"),
    ("Dê tempo à dúvida: caminhe, converse, durma. Algumas respostas aparecem longe da mesa de trabalho.", None),
    ("Seguir com uma dúvida aberta não é irresponsabilidade. Dá para agir no que já está claro e deixar o resto amadurecer.", None),
    ("A dúvida pode ser uma fase, e não um veredito.", "Salve para as noites de pergunta."),
], "y30", """
Tem noite em que a pergunta volta mesmo depois de todos os argumentos.

Al-Ghazali, pensador persa do século XI, conta na obra O libertador do erro (al-Munqidh min al-Dalal) um período de dúvida sobre a confiabilidade do conhecimento. Segundo o relato, ele não saiu desse estado por meio de uma prova ou de um argumento. Este carrossel é uma reflexão inspirada nesse episódio, e não uma citação literal.

Se a dúvida vier com angústia que não passa, conversar com alguém de confiança ou com um profissional também é cuidado.

Que pergunta você está carregando e talvez possa deixar descansar até amanhã?

Salve para reler e envie a quem anda cheio de perguntas.

Reflexão autoral inspirada em al-Ghazali, O libertador do erro.
""", ["#AlGhazali", "#Duvida", "#OLibertadorDoErro", "#FilosofiaIslamica", "#Perguntas", "#PensarComCalma", "#QuartaFeira", "#BoaSemana", "#TempoParaPensar", "#NoitesDePergunta"], 0,
    R("Abu Hamid al-Ghazali (1058-1111)", "Al-Munqidh min al-Dalal (O libertador do erro; em inglês, Deliverance from Error).",
      "https://iep.utm.edu/al-ghazali/",
      "a IEP descreve (seção 2) uma fase de ceticismo que, segundo ele, durou cerca de dois meses, e registra o relato de que a saída “não foi alcançada construindo uma prova ou reunindo um argumento”; a aplicação às dúvidas cotidianas é interpretação autoral."))

single("2026-12-30", "Francis Hutcheson", "alegrar-se com o outro",
       "A alegria com a felicidade de alguém também faz parte de quem você é.", "y30b", """
Torcer por alguém de verdade é uma forma discreta de afeto.

Francis Hutcheson, filósofo irlandês do século XVIII, descreveu em An Inquiry into the Original of our Ideas of Beauty and Virtue (1725) uma espécie de “senso público”: a disposição de se alegrar com a felicidade dos outros e de se afligir com a infelicidade deles, segundo a Stanford Encyclopedia. A frase da imagem é uma reflexão autoral inspirada nessa ideia.

Se a alegria alheia doer em você hoje, tudo bem. Procurar companhia ou ajuda também é cuidado.

Que boa notícia de alguém você comemorou por dentro este mês?

Salve e envie a quem merece uma torcida.

Frase autoral inspirada em Francis Hutcheson; não é citação literal.
""", ["#FrancisHutcheson", "#Alegria", "#Torcida", "#Benevolencia", "#SensoMoral", "#FilosofiaIrlandesa", "#QuartaFeira", "#BoaNoite", "#Afeto", "#AlegriaPartilhada"], 4,
       R("Francis Hutcheson (1694-1746)", "An Inquiry into the Original of our Ideas of Beauty and Virtue (1725).",
         "https://plato.stanford.edu/entries/hutcheson/",
         "a SEP lista entre os sentidos internos o “senso público” (Publick Sense), definido por Hutcheson como a determinação de se alegrar com a felicidade dos outros e de se afligir com a miséria deles; a aplicação ao cotidiano é interpretação autoral."))

# ===== QUI 31/12 — Husserl: tempo e melodia
car("2026-12-31", "Edmund Husserl", "o ano que ainda soa", [
    ("O ano que termina ainda toca dentro de você.", None),
    ("Dezembro pede balanço: o que deu certo, o que ficou pela metade. Mas muita coisa não cabe em lista.", None),
    ("Uma melodia não é uma nota solta. Quando a última chega, as anteriores ainda soam e dão sentido a ela.", None),
    ("Edmund Husserl estudou como vivemos o tempo: o que acabou de passar continua presente enquanto algo novo chega.", "Uma reflexão inspirada em Edmund Husserl"),
    ("Escolha uma nota do ano para levar, como uma pessoa, um lugar ou um hábito, e deixe as outras passarem.", None),
    ("O que doeu também faz parte da música. Não precisa apagar, só não precisa tocar mais alto que o resto.", None),
    ("Você não começa do zero amanhã. Começa de dentro de uma melodia.", "Salve para a virada."),
], "y31", """
O ano não acaba de uma vez. Ele vai ecoando nas conversas, nos lugares e nas lembranças.

Edmund Husserl, filósofo alemão, investigou a consciência do tempo em lições dadas entre 1905 e 1917 e publicadas em 1928. A melodia é um exemplo clássico nessa discussão: ouvimos cada nota ainda ligada à anterior. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a virada trouxer saudade ou solidão, procurar companhia ou ajuda também é cuidado.

Qual “nota” deste ano você quer levar para a próxima melodia?

Salve para reler e envie a quem está fechando um ciclo.

Reflexão autoral inspirada em Edmund Husserl, consciência do tempo.
""", ["#EdmundHusserl", "#Tempo", "#Melodia", "#Fenomenologia", "#FimDeAno", "#Reveillon", "#QuintaFeira", "#BoaNoite", "#BalancoDoAno", "#FilosofiaAlema"], 0,
    R("Edmund Husserl (1859-1938)", "Lições sobre a fenomenologia da consciência íntima do tempo (lições de 1905-1917, publicadas em 1928).",
      "https://plato.stanford.edu/entries/consciousness-temporal/",
      "a SEP (verbete Temporal Consciousness) usa a escuta de uma melodia, em que cada nota cede lugar à seguinte, para explicar a consciência do tempo, e o verbete sobre Edith Stein (https://plato.stanford.edu/entries/stein/) situa as lições de 1905-1917 e a publicação em 1928; a aplicação ao balanço de fim de ano é interpretação autoral."))

single("2026-12-31", "Sor Juana Inés de la Cruz", "pensar cozinhando",
       "Também se pensa bem mexendo uma panela: a ceia pode ser lugar de ideias.", "y31b", """
Quem cozinha para a virada sabe que a cabeça também trabalha entre uma panela e outra.

Sor Juana Inés de la Cruz, freira e pensadora mexicana do século XVII, escreve na Respuesta a Sor Filotea de la Cruz (1691): “Si Aristóteles hubiera guisado, mucho más hubiera escrito.” Em tradução livre: se Aristóteles tivesse cozinhado, teria escrito muito mais. A frase da imagem é uma reflexão autoral inspirada nessa passagem.

Se a noite de hoje tiver pouca companhia, procurar companhia ou ajuda também é cuidado.

Que ideia boa já apareceu para você no meio de uma tarefa simples?

Salve e envie a quem vai cozinhar para alguém hoje.

Frase da imagem autoral, inspirada em Sor Juana; a citação entre aspas é do original em espanhol.
""", ["#SorJuana", "#Reveillon", "#Ceia", "#Cozinhar", "#FilosofiaDaCozinha", "#MulheresNaFilosofia", "#QuintaFeira", "#BoaNoite", "#FimDeAno", "#PensarFazendo"], 4,
       R("Sor Juana Inés de la Cruz (1648 ou 1651-1695)", "Respuesta a Sor Filotea de la Cruz (1691).",
         "https://www.columbia.edu/cu/spanish/courses/spanish3349/07crisisimperio/sorjuanarespuesta.html",
         "a página reproduz o trecho: “Bien dijo Lupercio Leonardo, que bien se puede filosofar y aderezar la cena. Y yo suelo decir viendo estas cosillas: Si Aristóteles hubiera guisado, mucho más hubiera escrito.” A tradução é livre e a frase da imagem é autoral",
         "a frase em espanhol é citação literal verificada na página indicada; a frase da imagem é reflexão autoral, sem aspas"))

# ===== SEX 01/01 — Locke: ser o mesmo
car("2027-01-01", "John Locke", "continuar sendo você", [
    ("Você é a mesma pessoa de um ano atrás?", None),
    ("Janeiro costuma trazer a ideia de virar outra pessoa. Mas a gente leva o que viveu: nomes, casas, conversas.", None),
    ("Cobrar mudança total em um dia ignora o fio que liga o que você foi ao que é. Esse fio também é seu.", None),
    ("John Locke propôs que a identidade pessoal está na consciência que une momentos diferentes: eu me reconheço como quem viveu aquilo.", "Uma reflexão inspirada em John Locke"),
    ("Releia algo que você escreveu ou fotografou há um ano. Veja o que mudou e o que continua com a sua cara.", None),
    ("Mudar não exige romper. Dá para ajustar um hábito mantendo a história inteira.", None),
    ("Você começa o ano sendo você, com mais um capítulo.", "Envie a quem está recomeçando."),
], "y01", """
Primeiro dia do ano: a vontade de virar a página convive com a vontade de não perder o que já foi.

John Locke, filósofo inglês, acrescentou à segunda edição do Ensaio sobre o entendimento humano (1694) o capítulo sobre identidade e diversidade, em que a identidade da pessoa está ligada à consciência. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se o começo de ano pesar, procurar companhia ou ajuda também é cuidado.

O que do seu ano passado você faz questão de levar?

Salve para reler e envie a quem está começando o ano.

Reflexão autoral inspirada em John Locke, Ensaio sobre o entendimento humano, livro II, cap. 27.
""", ["#JohnLocke", "#AnoNovo", "#Identidade", "#Recomecar", "#FilosofiaInglesa", "#Memoria", "#SextaFeira", "#Janeiro", "#ContinuarSendoVoce", "#PrimeiroDiaDoAno"], 0,
    R("John Locke (1632-1704)", "Ensaio sobre o entendimento humano, livro II, cap. 27 (capítulo acrescentado em 1694, 2ª edição).",
      "https://plato.stanford.edu/entries/locke-personal-identity/",
      "a SEP cita Locke definindo a pessoa como um ser pensante e inteligente que pode considerar-se a si mesmo como o mesmo, e a identidade pessoal como identidade de consciência (2.27.9 e 2.27.23); a ligação com o começo de ano é interpretação autoral."))

single("2027-01-01", "Zenão de Cítio", "o naufrágio que reorienta",
       "Às vezes o naufrágio muda a rota para um lugar que a gente nem sabia procurar.", "y01b", """
Há perdas que, anos depois, a gente reconhece como o ponto em que a vida virou de direção.

Segundo Diógenes Laércio (século III), Zenão de Cítio sofreu um naufrágio a caminho de Atenas, conheceu a filosofia e teria dito que fez uma viagem próspera quando naufragou. É uma tradição transmitida por um biógrafo antigo. A frase da imagem é uma reflexão autoral inspirada nesse relato.

Se o ano que passou deixou perdas difíceis, procurar companhia ou ajuda também é cuidado, e ninguém precisa transformar dor em lição.

Que mudança de rota do seu passado hoje faz algum sentido?

Salve e envie a quem está recomeçando.

Frase autoral inspirada em Zenão de Cítio; relato transmitido por Diógenes Laércio, sem citação literal na imagem.
""", ["#ZenaoDeCitio", "#Estoicismo", "#AnoNovo", "#Recomecar", "#MudancaDeRota", "#FilosofiaAntiga", "#SextaFeira", "#Janeiro", "#Naufragio", "#NovoCiclo"], 4,
       R("Zenão de Cítio (c. 334-262 a.C.)", "Diógenes Laércio, Vidas e doutrinas dos filósofos ilustres, livro VII, 1-5.",
         "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Diogenes_Laertius/Lives_of_the_Eminent_Philosophers/7/Zeno*.html",
         "a tradução da página diz que ele naufragou numa viagem da Fenícia ao Pireu com um carregamento de púrpura, e registra o dito: “I made a prosperous voyage when I suffered shipwreck”; é um relato de biógrafo antigo, e a frase da imagem é interpretação autoral"))

# ===== SÁB 02/01 — Jane Addams: vizinhança
car("2027-01-02", "Jane Addams", "conhecer quem mora perto", [
    ("Você sabe o que se passa na vida de quem mora ao lado?", None),
    ("Cumprimentamos o vizinho na escada e no elevador, mas sabemos pouco do dia a dia dele.", None),
    ("Sem conhecer, é fácil imaginar o pior ou nem imaginar nada. A distância pequena vira um muro.", None),
    ("Jane Addams, que trabalhou na Hull House, em Chicago, falava em conhecimento solidário: aproximar-se das pessoas para entender seus problemas.", "Uma reflexão inspirada em Jane Addams"),
    ("Comece pequeno: pergunte o nome do filho da vizinha, ofereça um café, aprenda como se chama a rua.", None),
    ("Nem todo mundo quer conversa, e tudo bem. Respeitar o limite também é uma forma de boa vizinhança.", None),
    ("Perto também é lugar de encontro.", "Salve e envie a um vizinho."),
], "y02", """
Mora gente por perto que a gente cumprimenta há anos e quase não conhece.

Jane Addams, filósofa e reformadora social norte-americana, fundou a Hull House em Chicago. A Stanford Encyclopedia descreve a ética dela como guiada pelo “conhecimento solidário” (sympathetic knowledge), e a Hull House ganhou a confiança dos vizinhos aos poucos. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se você anda sem companhia, procurar companhia ou ajuda também é cuidado, e um bom começo pode estar na porta ao lado.

Quem mora perto de você e merece uma conversa?

Salve para reler e envie a um vizinho.

Reflexão autoral inspirada em Jane Addams, Hull House e conhecimento solidário.
""", ["#JaneAddams", "#Vizinhanca", "#HullHouse", "#ConhecimentoSolidario", "#Comunidade", "#FilosofiaPragmatista", "#Sabado", "#BoaNoite", "#BoaVizinhanca", "#Convivio"], 0,
    R("Jane Addams (1860-1935)", "Democracy and Social Ethics (1902); trabalho na Hull House (Chicago).",
      "https://plato.stanford.edu/entries/addams-jane/",
      "a SEP afirma que a ética de Addams era guiada pelo “conhecimento solidário” (sympathetic knowledge), descrito por ela como “o único caminho de abordagem de qualquer problema humano”, e que a Hull House ganhou a confiança dos vizinhos aos poucos; a aplicação ao cotidiano é interpretação autoral."))

single("2027-01-02", "Lady Damaris Masham", "explicar em vez de só mandar",
       "Ensinar com razões costuma ensinar mais do que mandar sem explicar.", "y02b", """
Quem educa alguém, em casa ou no trabalho, sabe como é fácil cair no “porque sim”.

Lady Damaris Masham, filósofa inglesa, publicou anonimamente Occasional Thoughts in Reference to a Vertuous or Christian Life (1705). A Stanford Encyclopedia diz que, para ela, a educação é o meio central de formar a virtude, e que a virtude se aprende pelo entendimento racional dos princípios morais, não apenas por regras. A frase da imagem é uma reflexão autoral inspirada nessa leitura.

Se educar anda cansativo, dividir o peso com alguém de confiança também é cuidado.

Que “porque sim” seu merece uma explicação hoje?

Salve e envie a quem cuida de crianças ou ensina alguém.

Frase autoral inspirada em Lady Masham; não é citação literal.
""", ["#DamarisMasham", "#Educar", "#Explicar", "#Criacao", "#FilosofiaInglesa", "#MulheresNaFilosofia", "#Sabado", "#BoaNoite", "#Paternidade", "#Aprender"], 4,
       R("Lady Damaris Masham (1658-1708)", "Occasional Thoughts in Reference to a Vertuous or Christian Life (1705).",
         "https://plato.stanford.edu/entries/lady-masham/",
         "a SEP afirma que a educação é o meio central para inculcar a virtude, e que, na leitura do verbete, a virtude se aprende não por preceito, mas pelo entendimento racional dos princípios morais; a aplicação ao cotidiano é interpretação autoral."))

# ===== DOM 03/01 — Vico: aprender fazendo
car("2027-01-03", "Giambattista Vico", "saber fazendo", [
    ("A gente entende melhor aquilo que já fez com as próprias mãos.", None),
    ("Ler sobre cozinhar, plantar, consertar ou escrever dá uma ideia. Fazer devolve outra, mais lenta e mais firme.", None),
    ("Esperamos saber tudo antes de começar. Mas boa parte do saber só aparece no meio do caminho, errando um pouco.", None),
    ("Giambattista Vico, em 1710, defendeu que conhecemos de verdade o que fazemos: o verdadeiro e o feito se convertem.", "Uma reflexão inspirada em Giambattista Vico"),
    ("Escolha uma coisa simples para fazer hoje do começo ao fim: um molho, um conserto, uma carta.", None),
    ("O resultado não precisa ficar bonito. Precisa ficar feito, para você aprender o que só o fazer ensina.", None),
    ("Todo saber guarda um pouco de coisa feita.", "Salve para o próximo domingo."),
], "y03", """
Domingo é bom dia para aprender com a mão antes de aprender com a cabeça.

Giambattista Vico, filósofo italiano, formulou o princípio “verum et factum convertuntur”: o verdadeiro e o feito são convertíveis (De antiquissima Italorum sapientia, 1710), segundo a Stanford Encyclopedia. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se o domingo trouxer vazio, procurar companhia ou ajuda também é cuidado, e fazer algo com outra pessoa pode ajudar.

O que você aprendeu fazendo, e não lendo?

Salve para reler e envie a quem aprende com as mãos.

Reflexão autoral inspirada em Giambattista Vico, De antiquissima Italorum sapientia.
""", ["#GiambattistaVico", "#AprenderFazendo", "#VerumFactum", "#MaoNaMassa", "#FilosofiaItaliana", "#SaberFazer", "#Domingo", "#DomingoDeReflexao", "#Artesanato", "#Pratica"], 0,
    R("Giambattista Vico (1668-1744)", "De antiquissima Italorum sapientia (1710); Scienza nuova (1725, 1730, 1744).",
      "https://plato.stanford.edu/entries/vico/",
      "a SEP apresenta o princípio verum et factum convertuntur (o verdadeiro e o feito são convertíveis) e a data de 1710 para a obra; a aplicação ao aprender fazendo é interpretação autoral."))

single("2027-01-03", "Eva Feder Kittay", "quem cuida também precisa de apoio",
       "Quem cuida de alguém também precisa de quem cuide de si.", "y03b", """
Cuidar é trabalho, mesmo quando é feito por amor e sem salário.

Eva Feder Kittay, filósofa norte-americana, argumenta em Love's Labor (1999) que o trabalho de cuidar de quem depende de nós quase não aparece na teoria política nem nas políticas sociais, e que as teorias de justiça precisam ser repensadas por isso, segundo a descrição da editora. A frase da imagem é uma reflexão autoral inspirada nessa ideia.

Se você cuida de alguém e está exausto, pedir ajuda também é cuidado.

Quem poderia dividir com você uma tarefa desta semana?

Salve e envie a quem cuida de alguém.

Frase autoral inspirada em Eva Feder Kittay; não é citação literal.
""", ["#EvaKittay", "#Cuidado", "#EticaDoCuidado", "#QuemCuida", "#Dependencia", "#FilosofiaFeminista", "#Domingo", "#BoaNoite", "#PedirAjuda", "#Cuidadores"], 4,
       R("Eva Feder Kittay (n. 1946)", "Love's Labor: Essays on Women, Equality, and Dependency (1999; 2ª ed. 2020).",
         "https://www.routledge.com/Loves-Labor-Essays-on-Women-Equality-and-Dependency/Kittay/p/book/9781138089921",
         "a descrição da editora diz que o trabalho de cuidar de dependentes não figura na teoria política nem na política social, que as instituições falham em apoiar quem cuida e que as teorias de justiça e de moral precisam ser reconfiguradas; a aplicação ao cotidiano é interpretação autoral."))
