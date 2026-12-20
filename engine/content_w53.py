# -*- coding: utf-8 -*-
"""Conteúdo da semana 21/12 a 27/12/2026 (14 posts): 7 carrosséis (A) + 7 imagens únicas (B)."""
from content_w42 import norm, tags30
from content_w50 import car as _car, single as _single, R
import content_w50 as W

POSTS = W.POSTS
POSTS.clear()


def car(date, ph, theme, slides, prefix, body, tags, off, ref):
    _car(date, ph, theme, slides, prefix, body.strip() + "\n\n@doni7m", tags, off, ref)


def single(date, ph, theme, text, scene, body, tags, off, ref):
    _single(date, ph, theme, text, f"Uma reflexão inspirada em {ph}", scene, body.strip() + "\n\n@doni7m", tags, off, ref)


# ===== SEG 21/12 — Ibn Rushd: perguntar com cuidado
car("2026-12-21", "Ibn Rushd", "a pergunta que a gente evita", [
    ("Qual pergunta você anda evitando fazer?", None),
    ("Na reunião, à mesa, na cabeça antes de dormir: a dúvida aparece e a gente muda de assunto.", None),
    ("Evitar parece mais seguro. Mas a pergunta engolida continua ali, ocupando espaço e esquentando por dentro.", None),
    ("Ibn Rushd, o Averroes, defendeu o valor da filosofia e de pensar com o máximo de rigor. Perguntar bem é uma forma de respeito.", "Uma reflexão inspirada em Ibn Rushd"),
    ("Escreva a pergunta em uma frase só. Depois decida a quem fazê-la: a você, a alguém de confiança ou a um livro.", None),
    ("Nem toda pergunta tem resposta pronta, e algumas pedem tempo. Ficar em dúvida por um período também faz parte.", None),
    ("Uma pergunta honesta já é um passo. A resposta pode vir devagar.", "Salve para voltar a ela."),
], "v21", """
Tem pergunta que a gente carrega por meses sem dizer em voz alta.

Ibn Rushd (Averroes), filósofo de Córdoba do século XII, escreveu o Tratado Decisivo, uma defesa do valor da filosofia e do uso rigoroso da razão. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a dúvida vier acompanhada de angústia, conversar com alguém de confiança ou com um profissional também é cuidado.

Qual pergunta você gostaria de conseguir fazer esta semana?

Salve para reler e envie a quem está cheio de dúvidas.

Reflexão autoral inspirada em Ibn Rushd, Tratado Decisivo.
""", ["#IbnRushd", "#Averroes", "#FilosofiaMedieval", "#Perguntas", "#Duvida", "#PensarComCuidado", "#SegundaFeira", "#BoaSemana", "#Curiosidade", "#FilosofiaIslamica"], 0,
    R("Ibn Rushd (Averroes) (1126-1198)", "Tratado Decisivo (Faṣl al-Maqāl).",
      "https://plato.stanford.edu/entries/ibn-rushd/",
      "a SEP apresenta o Tratado Decisivo como argumento em favor do valor da filosofia e descreve a demonstração como a forma mais perfeita de reflexão; a relação com o hábito de evitar perguntas pessoais é interpretação autoral."))

single("2026-12-21", "Philippa Foot", "ajustar uma tendência",
       "Caráter se constrói corrigindo, aos poucos, a tendência que a gente já conhece em si.", "v21b", """
Quase todo mundo sabe onde costuma escorregar: adiar, se calar, reagir rápido demais.

Philippa Foot, filósofa britânica, descreveu virtude como uma disposição que corrige alguma tendência ruim ou perigosa comum aos seres humanos (Virtues and Vices, 1978). A frase da imagem é uma reflexão autoral inspirada nessa ideia.

Qual tendência sua merece um pequeno ajuste esta semana?

Salve e envie a quem está se conhecendo melhor.

Frase autoral inspirada em Philippa Foot; não é citação literal.
""", ["#PhilippaFoot", "#Virtude", "#Carater", "#Autoconhecimento", "#PequenosAjustes", "#FilosofiaMoral", "#SegundaFeira", "#BoaNoite", "#Habitos", "#CrescerDevagar"], 4,
       R("Philippa Foot (1920-2010)", "Virtues and Vices (1978).",
         "https://plato.stanford.edu/entries/philippa-foot/",
         "a SEP descreve a virtude, em Foot, como disposição da vontade, benéfica, que corrige alguma tendência ruim ou perigosa característica dos seres humanos em geral."))

# ===== TER 22/12 — Berlin: escolhas têm custo
car("2026-12-22", "Isaiah Berlin", "toda escolha custa algo", [
    ("Toda escolha boa deixa alguma coisa boa para trás.", None),
    ("Aceitar o convite ou ficar em casa. Mudar de cidade ou ficar perto de quem ama. Duas coisas valiosas, uma vaga só.", None),
    ("Se esperamos uma opção sem perdas, toda decisão parece erro. A dúvida cresce e a vida fica esperando.", None),
    ("Isaiah Berlin, filósofo britânico, defendeu o pluralismo de valores: coisas boas podem entrar em conflito, e escolher uma pode custar outra.", "Uma reflexão inspirada em Isaiah Berlin"),
    ("Antes de decidir, escreva o que você ganha e o que aceita perder. Dizer a perda em voz alta tira parte do susto.", None),
    ("Há escolhas que não dependem só de você: dinheiro, saúde, família. Decidir dentro do possível também é decidir.", None),
    ("Escolher é aceitar um custo com os olhos abertos.", "Salve para a próxima decisão."),
], "v22", """
Nem toda dúvida é falta de coragem. Às vezes é peso de duas coisas boas.

Isaiah Berlin, pensador britânico do século XX, tornou o pluralismo de valores um tema central: valores legítimos podem entrar em conflito, e escolher um pode significar abrir mão de outro. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a decisão estiver pesando demais, conversar com alguém de confiança ou com um profissional também é cuidado.

Que escolha recente custou algo bom e ainda assim valeu?

Salve para reler e envie a quem está decidindo algo difícil.

Reflexão autoral inspirada em Isaiah Berlin, pluralismo de valores.
""", ["#IsaiahBerlin", "#Escolhas", "#Decisoes", "#PluralismoDeValores", "#Perdas", "#FilosofiaPolitica", "#TercaFeira", "#BoaSemana", "#DecisaoDificil", "#AbrirMao"], 6,
    R("Isaiah Berlin (1909-1997)", "Dois conceitos de liberdade (Two Concepts of Liberty, 1958) e escritos sobre pluralismo de valores.",
      "https://plato.stanford.edu/entries/berlin/",
      "a SEP apresenta o pluralismo de valores como tema central de Berlin; a leitura de que escolher entre fins igualmente últimos implica sacrificar alguns consta da seção sobre pluralismo (resumo)."))

single("2026-12-22", "Sexto Empírico", "segurar o julgamento",
       "Nem toda opinião precisa nascer hoje. Segurar o julgamento por um instante pode trazer paz.", "v22b", """
Alguém falou algo, uma notícia chegou, e a cabeça já fechou o veredito.

Sexto Empírico, filósofo cético do século II, descreveu a suspensão do juízo como um caminho que traz tranquilidade (Esboços Pirrônicos). A frase da imagem é uma reflexão autoral inspirada nisso.

Sobre o que você pode esperar um dia antes de opinar?

Salve e envie a quem anda cheio de certezas apressadas.

Frase autoral inspirada em Sexto Empírico; não é citação literal.
""", ["#SextoEmpirico", "#Ceticismo", "#Pirronismo", "#Tranquilidade", "#SuspenderOJuizo", "#FilosofiaAntiga", "#TercaFeira", "#BoaNoite", "#Calma", "#PausaParaPensar"], 9,
       R("Sexto Empírico (século II d.C.)", "Esboços Pirrônicos (Outlines of Pyrrhonism / Outlines of Skepticism).",
         "https://plato.stanford.edu/entries/skepticism-ancient/",
         "a SEP descreve a investigação cética que leva à suspensão do juízo (epochê), que traz sua própria paz de espírito (PH 1.25-30)."))

# ===== QUA 23/12 — Astell: o que se usa, cresce
car("2026-12-23", "Mary Astell", "a mente cresce quando é usada", [
    ("Quando foi a última vez que você estudou algo só porque quis?", None),
    ("A rotina pede o que já sabemos fazer. O resto fica guardado, e a gente passa a achar que não leva jeito.", None),
    ("É um engano comum: confundir falta de prática com falta de capacidade.", None),
    ("Mary Astell, filósofa inglesa do século XVII, escreveu que usar nossas capacidades as melhora e as aumenta. E defendia que as mulheres cultivassem a mente.", "Uma reflexão inspirada em Mary Astell"),
    ("Escolha dez minutos por dia: uma página difícil, uma palavra nova, uma conta feita à mão. Pouco, mas todo dia.", None),
    ("Cansaço e falta de tempo são reais. Começar pequeno respeita o seu limite.", None),
    ("A mente, como o corpo, responde ao que a gente pratica.", "Salve para começar hoje."),
], "v23", """
Muita gente se afastou do que gostava de aprender e ficou com a impressão de que perdeu o dom.

Mary Astell, filósofa inglesa, publicou em 1694 e 1697 A Serious Proposal to the Ladies, um método para o aperfeiçoamento da mente. Nesse livro aparece a ideia de que o uso de nossas capacidades as melhora e as aumenta. Este carrossel é uma reflexão inspirada nela, e não uma citação literal.

Se a falta de ânimo durar e pesar, conversar com alguém de confiança ou com um profissional também é cuidado.

O que você gostaria de reaprender, só por prazer?

Salve para reler e envie a quem merece um tempo de estudo.

Reflexão autoral inspirada em Mary Astell, A Serious Proposal to the Ladies.
""", ["#MaryAstell", "#Estudar", "#Aprender", "#MenteCuriosa", "#FilosofiaModerna", "#Educacao", "#QuartaFeira", "#BoaSemana", "#VontadeDeAprender", "#UmPoucoPorDia"], 12,
    R("Mary Astell (1666-1731)", "A Serious Proposal to the Ladies, Parts I and II (1694, 1697).",
      "https://plato.stanford.edu/entries/astell/",
      "a SEP cita, em A Serious Proposal (pp. 175-176), a ideia de que o uso de nossos poderes os melhora e aumenta, e apresenta a obra como método para o aperfeiçoamento da mente das mulheres."))

single("2026-12-23", "Avicena", "presença de si no silêncio",
       "No silêncio, algo em você continua sabendo que existe.", "v23b", """
Quando o barulho acaba, nem sempre vem o vazio. Às vezes vem a gente.

Avicena, filósofo persa medieval, imaginou um homem criado suspenso no ar, sem sentir o mundo, que ainda assim afirmaria a própria existência: o argumento do homem voador, na parte sobre a alma do Livro da Cura. A frase da imagem é uma reflexão autoral inspirada nele.

Se o silêncio estiver pesado demais, procurar companhia ou ajuda também é cuidado.

Em que momento do dia você se percebe mais presente?

Salve e envie a quem precisa de um instante de calma.

Frase autoral inspirada em Avicena; não é citação literal.
""", ["#Avicena", "#IbnSina", "#HomemVoador", "#Silencio", "#Presenca", "#FilosofiaPersa", "#QuartaFeira", "#BoaNoite", "#Autoconsciencia", "#MomentoDeCalma"], 15,
       R("Avicena (Ibn Sina)", "Livro da Cura (Kitab al-Shifa), parte sobre a alma: argumento do homem voador/flutuante.",
         "https://en.wikipedia.org/wiki/Floating_man",
         "a fonte descreve a experiência de pensamento: alguém criado suspenso, sem percepção sensorial, ainda afirmaria a própria existência; datas de vida não confirmadas nas fontes lidas e por isso omitidas."))

# ===== QUI 24/12 — Oakeshott: conversar não é vencer
car("2026-12-24", "Michael Oakeshott", "conversar sem querer vencer", [
    ("E se a conversa de hoje não precisasse ter vencedor?", None),
    ("À mesa cheia, alguém toca num assunto delicado e todo mundo se arma. Cada um quer ter razão antes do café.", None),
    ("Discutir cansa porque o objetivo vira ganhar. Sobra pouco espaço para ouvir o que o outro viveu.", None),
    ("Michael Oakeshott, filósofo britânico, via o pensar como uma conversa entre vozes diferentes. Para ele, conversar não é o mesmo que discutir.", "Uma reflexão inspirada em Michael Oakeshott"),
    ("Experimente perguntar: como foi isso para você? E espere a resposta inteira. Sem corrigir, sem rebater.", None),
    ("Se um assunto machuca, mudar de assunto também é cuidado. Nem toda mesa precisa resolver tudo.", None),
    ("Uma boa conversa deixa as pessoas um pouco mais perto.", "Envie a quem senta com você à mesa."),
], "v24", """
Nem toda mesa cheia é fácil. Mas dá para conversar sem transformar tudo em disputa.

Michael Oakeshott, filósofo britânico do século XX, pensou os modos de pensar como vozes numa conversa, e a conversa como algo diferente de um argumento. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se hoje a companhia faltar ou o encontro pesar, procurar companhia ou ajuda também é cuidado.

Qual conversa recente deixou você mais perto de alguém?

Salve para reler e envie a quem vai se sentar ao seu lado.

Reflexão autoral inspirada em Michael Oakeshott, a metáfora da conversa.
""", ["#MichaelOakeshott", "#Conversa", "#Ouvir", "#Convivio", "#Familia", "#FilosofiaBritanica", "#QuintaFeira", "#BoaNoite", "#Escuta", "#MesaCheia"], 18,
    R("Michael Oakeshott (1901-1990)", "Experience and Its Modes (1933); Rationalism in Politics and Other Essays.",
      "https://plato.stanford.edu/entries/oakeshott/",
      "a SEP descreve modos de pensamento como vozes numa conversa e afirma que uma conversa não é uma argumentação; o ensaio de 1959 sobre a voz da poesia não aparece na SEP e não foi usado como fonte."))

single("2026-12-24", "Aristipo de Cirene", "o que está ao alcance hoje",
       "O que está ao alcance hoje já é bastante: um prato, uma luz acesa, uma voz conhecida.", "v24b", """
Entre o que passou e o que ainda vem, existe a mesa de hoje.

Aristipo de Cirene, filósofo grego do século IV a.C., é associado a valorizar o prazer presente em vez de adiá-lo para um futuro incerto. A frase da imagem é uma reflexão autoral inspirada nessa tradição.

Se a mesa estiver vazia ou a saudade apertar, procurar companhia ou ajuda também é cuidado.

O que está ao seu alcance agora e merece um minuto de atenção?

Salve e envie a quem precisa de uma pausa.

Frase autoral inspirada em Aristipo; não é citação literal.
""", ["#Aristipo", "#Cirenaicos", "#Presente", "#PequenosPrazeres", "#FilosofiaGrega", "#Gratidao", "#QuintaFeira", "#BoaNoite", "#AquiEAgora", "#UmDiaDeCada"], 21,
       R("Aristipo de Cirene (c. 435-356 a.C.)", "Tradição cirenaica, relatada em Diógenes Laércio, Vidas, livro 2.",
         "https://iep.utm.edu/2011/aristip/",
         "a IEP diz que Aristipo aconselhava não adiar os prazeres disponíveis por prazeres futuros; a SEP (Cyrenaics) descreve o prazer como existente só enquanto sentido e cita Eliano sobre só o presente ser nosso; fontes antigas são tardias e discutidas."))

# ===== SEX 25/12 — Lefebvre: momentos
car("2026-12-25", "Henri Lefebvre", "momentos no meio da rotina", [
    ("Quantos dias parecem o mesmo dia repetido?", None),
    ("Acordar, ir, responder, comer rápido, dormir. A rotina dá segurança e, aos poucos, deixa tudo igual.", None),
    ("Nessa repetição, a semana passa e a gente quase não vê nada. O dia acaba sem deixar lembrança.", None),
    ("Henri Lefebvre, filósofo francês, estudou a vida cotidiana. Para ele, no meio da banalidade surgem momentos de clareza e presença.", "Uma reflexão inspirada em Henri Lefebvre"),
    ("Hoje, escolha um momento e fique nele um minuto inteiro: o café, a luz na janela, a voz de alguém querido.", None),
    ("Rotina nem sempre é vilã. Ela sustenta contas, cuidados e afetos. O ponto é não deixar que ocupe tudo.", None),
    ("A semana é feita de dias comuns e de pequenos intervalos de presença.", "Salve para lembrar de parar um minuto."),
], "v25", """
Dias repetidos podem esconder pequenos momentos que a gente nem repara.

Henri Lefebvre, filósofo francês do século XX, escreveu a Crítica da vida cotidiana (a partir de 1947). Nela, a banalidade do dia a dia convive com momentos de clareza e presença. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se os dias estiverem pesando mais que o comum, conversar com alguém de confiança ou com um profissional também é cuidado.

Qual foi o último momento em que você parou de verdade?

Salve para reler e envie a quem anda no automático.

Reflexão autoral inspirada em Henri Lefebvre, Crítica da vida cotidiana.
""", ["#HenriLefebvre", "#VidaCotidiana", "#Rotina", "#Presenca", "#MomentosSimples", "#FilosofiaFrancesa", "#SextaFeira", "#BoaNoite", "#Cotidiano", "#ParaEPerceber"], 24,
    R("Henri Lefebvre (1901-1991)", "Crítica da vida cotidiana (Critique de la vie quotidienne, 1947; vols. 2 e 3, 1961 e 1981).",
      "https://sites.ualberta.ca/~rshields/f/lefedl.html",
      "o texto de Rob Shields descreve a banalidade do cotidiano moderno em Lefebvre e os momentos de clareza e presença como saídas dessa alienação; The Collector (https://www.thecollector.com/henri-lefebvre-critique-everyday-life/) confirma a leitura geral."))

single("2026-12-25", "Mikhail Bakhtin", "ouvir como resposta",
       "Ouvir de verdade já é uma forma de responder a quem fala com você.", "v25b", """
Nem toda resposta precisa de palavras. Às vezes é só atenção inteira.

Mikhail Bakhtin, pensador russo, ligou a linguagem ao diálogo: o que dizemos responde ao que já foi dito e espera uma resposta. Estudos sobre sua filosofia do ato falam também de responsabilidade diante do outro. A frase da imagem é uma reflexão autoral inspirada nisso.

Quem merece hoje a sua atenção inteira?

Salve e envie a quem sabe ouvir.

Frase autoral inspirada em Mikhail Bakhtin; não é citação literal.
""", ["#MikhailBakhtin", "#Dialogo", "#Escuta", "#Atencao", "#Relacoes", "#FilosofiaRussa", "#SextaFeira", "#BoaNoite", "#OuvirDeVerdade", "#Presenca"], 27,
       R("Mikhail Bakhtin (datas não confirmadas nas fontes lidas)", "Dialogismo; Rumo a uma filosofia do ato.",
         "https://en.wikipedia.org/wiki/Dialogic",
         "a fonte descreve o dialogismo como a ideia de que o que se diz responde ao que foi dito antes e antecipa uma resposta; o artigo de Apressyan (https://journals.ysu.am/bulletin-ysu-phil-psych/en/article/view/13498) trata da responsabilidade (answerability) diante do outro."))

# ===== SAB 26/12 — Cavendish: imaginar
car("2026-12-26", "Margaret Cavendish", "imaginar também é pensar", [
    ("Onde você vai quando deixa a imaginação solta?", None),
    ("No ônibus, na fila, na pia da cozinha: a cabeça cria cenas e a gente as dispensa como bobagem.", None),
    ("Parece perda de tempo, até notar quantas decisões nasceram de uma cena imaginada antes.", None),
    ("Margaret Cavendish, filósofa inglesa do século XVII, escreveu ficção e poesia com ideias filosóficas, como em The Blazing World (1666).", "Uma reflexão inspirada em Margaret Cavendish"),
    ("Reserve uns minutos para imaginar sem objetivo: um lugar, uma conversa, uma casa. Anote uma linha do que apareceu.", None),
    ("Imaginar não substitui agir. Serve para ensaiar possibilidades antes de pedir tanto à realidade.", None),
    ("Alguns mundos começam como uma cena que ninguém viu ainda.", "Salve para lembrar de imaginar."),
], "v26", """
Imaginar não é fugir. Às vezes é ensaiar.

Margaret Cavendish, filósofa e escritora inglesa do século XVII, escreveu poemas, peças e ficção em que ideias filosóficas aparecem em forma de experimento de pensamento, como em The Blazing World (1666). Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a cabeça estiver cheia de cenários ruins e a ansiedade pesar, conversar com alguém de confiança ou com um profissional também é cuidado.

Que mundo você gostaria de visitar só em pensamento hoje?

Salve para reler e envie a quem vive criando histórias.

Reflexão autoral inspirada em Margaret Cavendish, The Blazing World.
""", ["#MargaretCavendish", "#Imaginacao", "#Ficcao", "#FilosofiaModerna", "#Criatividade", "#MulheresFilosofas", "#Sabado", "#BoaNoite", "#ImaginarEPensar", "#MundosPossiveis"], 3,
    R("Margaret Cavendish (1623-1673)", "The Description of a New World, Called the Blazing World (1666); Observations upon Experimental Philosophy (1666).",
      "https://plato.stanford.edu/entries/margaret-cavendish/",
      "a SEP afirma que Cavendish escreveu peças, poemas e ficção que exibem argumentos e experimentos de pensamento filosóficos e que suas imaginações são figuras vivas e criativas; a relação com o ato de ensaiar possibilidades é interpretação autoral."))

single("2026-12-26", "Kuki Shūzō", "estilo próprio, sem alarde",
       "Estilo próprio é um jeito de estar no mundo sem alarde.", "v26b", """
Há quem chame atenção sem fazer barulho: no gesto, na roupa, no jeito de chegar.

Kuki Shūzō, filósofo japonês, analisou o iki, estilo da cultura urbana de Edo, em A estrutura do iki (1930). A frase da imagem é uma reflexão autoral inspirada nesse interesse pelo estilo, e a leitura de discrição é interpretação nossa.

Qual detalhe seu é só seu, mesmo sem chamar atenção?

Salve e envie a quem tem um estilo próprio.

Frase autoral inspirada em Kuki Shūzō; não é citação literal.
""", ["#KukiShuzo", "#Iki", "#FilosofiaJaponesa", "#EstiloProprio", "#Discricao", "#Estetica", "#Sabado", "#BoaNoite", "#JeitoProprio", "#CulturaJaponesa"], 6,
       R("Kuki Shūzō (1888-1941)", "A estrutura do iki (Iki no kōzō, 1930).",
         "https://en.wikipedia.org/wiki/Sh%C5%ABz%C5%8D_Kuki",
         "a fonte descreve a obra como análise fenomenológica do iki, variedade de cultura elegante de Edo e um dos valores essenciais da cultura japonesa; a ideia de discrição e de estilo próprio sem alarde é interpretação autoral."))

# ===== DOM 27/12 — Scheler: ordem de valores
car("2026-12-27", "Max Scheler", "o que merece o seu melhor", [
    ("O que merece o seu melhor esta semana?", None),
    ("Tudo pede atenção ao mesmo tempo: mensagens, listas, compromissos. A urgência fala mais alto.", None),
    ("Sem uma ordem, o urgente ocupa o lugar do importante, e o dia termina cheio, mas sem sentido.", None),
    ("Max Scheler, filósofo alemão, pensou os valores em graus: do prazer e da utilidade à vitalidade, à cultura e ao sagrado.", "Uma reflexão inspirada em Max Scheler"),
    ("Liste três coisas da semana e pergunte a cada uma: isso cuida de quê? Do corpo, do trabalho, de alguém, de você?", None),
    ("Prazer e utilidade não são vilões. Fazem parte da vida. O cuidado é não deixar que decidam tudo sozinhos.", None),
    ("Dar o melhor a poucas coisas é uma forma de respeitar o tempo.", "Salve para a próxima lista."),
], "v27", """
Quando tudo parece igualmente urgente, falta uma ordem, e não força de vontade.

Max Scheler, filósofo alemão, propôs em Formalismo na ética e ética material dos valores (1913 e 1916) uma hierarquia de tipos de valor: prazer, utilidade, vitalidade, cultura e santidade. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a lista estiver sufocando você, dividir o peso com alguém de confiança ou com um profissional também é cuidado.

O que merece o seu melhor nesta semana?

Salve para reler e envie a quem está sobrecarregado.

Reflexão autoral inspirada em Max Scheler, ética material dos valores.
""", ["#MaxScheler", "#Valores", "#Prioridades", "#FilosofiaAlema", "#Fenomenologia", "#OQueImporta", "#Domingo", "#DomingoDeReflexao", "#Foco", "#EscolherBem"], 9,
    R("Max Scheler (1874-1928)", "Formalismo na ética e ética material dos valores (Der Formalismus in der Ethik und die materiale Wertethik, 1913 e 1916).",
      "https://plato.stanford.edu/entries/scheler/",
      "a SEP afirma que a hierarquia dos tipos de valor, do mais baixo ao mais alto, é: prazer, utilidade, vitalidade, cultura e santidade; a aplicação à rotina semanal é interpretação autoral."))

single("2026-12-27", "Pico della Mirandola", "um próximo passo",
       "Você não precisa ser só o que já foi. Há espaço para um próximo passo.", "v27b", """
O ano está terminando, mas ninguém precisa decidir quem vai ser em uma noite.

Giovanni Pico della Mirandola, filósofo italiano do século XV, escreveu em 1486 um discurso mais tarde chamado Oração sobre a dignidade do homem. A leitura tradicional vê na abertura a ideia de que o ser humano pode se tornar o que quiser; estudiosos discutem esse sentido. A frase da imagem é uma reflexão autoral inspirada nessa leitura tradicional.

Que passo pequeno você gostaria de dar antes do fim do ano?

Salve e envie a quem está recomeçando.

Frase autoral inspirada em Pico della Mirandola; não é citação literal.
""", ["#PicoDellaMirandola", "#Renascimento", "#Recomecar", "#ProximoPasso", "#FilosofiaRenascentista", "#DignidadeHumana", "#Domingo", "#BoaNoite", "#NovoCiclo", "#UmPassoDeCada"], 12,
       R("Giovanni Pico della Mirandola (1463-1494)", "Discurso de 1486, conhecido como Oration on the Dignity of Man (De hominis dignitate).",
         "https://plato.stanford.edu/entries/pico-della-mirandola/",
         "a SEP diz que Pico não deu título ao discurso, escrito como introdução às Conclusiones de 1486, e registra a leitura tradicional da abertura como afirmação de liberdade e dignidade, que a própria SEP contesta; a frase usa só a leitura tradicional, de forma livre."))
