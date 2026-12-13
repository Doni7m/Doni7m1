# -*- coding: utf-8 -*-
"""Conteúdo da semana 14/12 a 20/12/2026 (14 posts): 7 carrosséis (A) + 7 imagens únicas (B)."""
from content_w42 import norm, tags30
from content_w50 import car as _car, single as _single, R
import content_w50 as W

POSTS = W.POSTS
POSTS.clear()


def car(date, ph, theme, slides, prefix, body, tags, off, ref):
    _car(date, ph, theme, slides, prefix, body.strip() + "\n\n@doni7m", tags, off, ref)


def single(date, ph, theme, text, scene, body, tags, off, ref):
    _single(date, ph, theme, text, f"Uma reflexão inspirada em {ph}", scene, body.strip() + "\n\n@doni7m", tags, off, ref)


# ===== SEG 14/12 — al-Kindi: apego e perda
car("2026-12-14", "al-Kindi", "perder coisas sem perder a si", [
    ("O que sobraria de você se uma coisa querida sumisse hoje?", None),
    ("A caneca quebra, o celular cai, um plano é cancelado. E o dia inteiro parece ter ido junto.", None),
    ("Quase sempre a dor não é só pelo objeto. É pela segurança que a gente tinha guardado dentro dele.", None),
    ("Al-Kindi, filósofo de Bagdá, pensou a tristeza ligada ao apego àquilo que pode ser tirado. E convidava a olhar para o que permanece.", "Uma reflexão inspirada em al-Kindi"),
    ("Faça uma lista curta do que ninguém leva: o que você aprendeu, o que já viveu, o jeito como trata as pessoas.", None),
    ("Isso não torna toda perda pequena. Há lutos que pedem tempo, colo e companhia, sem pressa de resolver.", None),
    ("As coisas passam pela sua mão. Você não se resume a elas.", "Salve para reler quando algo faltar."),
], "u14", """
Perder uma coisa querida pode bagunçar mais do que a gente esperava.

Al-Kindi, filósofo árabe do século IX, escreveu um texto de consolo sobre como afastar a tristeza. Ali, ela aparece ligada ao apego a bens que podem ser perdidos, e o convite é voltar o desejo para o que é mais estável. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se a perda for grande e a tristeza não der trégua, procurar companhia ou ajuda profissional também é cuidado.

O que você tem que ninguém consegue tirar?

Salve para reler e envie a quem perdeu algo que amava.

Reflexão autoral inspirada em al-Kindi, Sobre como afastar a tristeza.
""", ["#AlKindi", "#FilosofiaArabe", "#Desapego", "#Perda", "#Consolo", "#Tristeza", "#FilosofiaMedieval", "#SegundaFeira", "#BoaSemana", "#OQuePermanece"], 0,
    R("al-Kindi (c. 801-c. 873)", "Sobre como afastar a tristeza (On Dispelling Sadness).",
      "https://plato.stanford.edu/archives/spr2022/entries/al-kindi/",
      "texto de consolação; a tristeza vem do apego a bens materiais sujeitos a perda; dirigir o desejo ao que é estável."))

single("2026-12-14", "Zhu Xi", "ler devagar",
       "Uma página lida com calma pode ficar mais tempo em você do que um livro inteiro na pressa.", "u14b", """
Em dezembro a gente faz a conta do que leu, viu e terminou. Talvez a conta seja outra.

Zhu Xi, pensador chinês do século XII, aconselhava ler menos e conhecer a fundo o que se lê, voltando ao texto quantas vezes fosse preciso. A frase da imagem é uma reflexão autoral inspirada nisso.

Que trecho merece uma segunda leitura sua?

Salve e envie a quem anda lendo correndo.

Frase autoral inspirada em Zhu Xi; não é citação literal.
""", ["#ZhuXi", "#FilosofiaChinesa", "#Leitura", "#LerDevagar", "#Livros", "#Confucionismo", "#SegundaFeira", "#BoaNoite", "#Releitura", "#SemPressa"], 3,
       R("Zhu Xi (1130-1200)", "Conversas do Mestre Zhu, trechos sobre método de leitura.",
         "https://froginawell.net/frog/2009/04/zhu-xi-on-liberal-education/",
         "aconselha ler menos e com familiaridade profunda, e reler."))

# ===== TER 15/12 — Baier: confiança
car("2026-12-15", "Annette Baier", "a confiança que sustenta o dia", [
    ("Você já reparou em quanta gente você confia antes do almoço?", None),
    ("O motorista, a padeira, quem busca a criança, quem guarda a sua chave. Quase nada disso passa pelo pensamento.", None),
    ("A confiança só costuma aparecer quando falta. Uma promessa quebrada e, de repente, tudo pede conferência.", None),
    ("Annette Baier comparou a confiança ao ar: a gente nota quando fica escassa ou poluída. Confiar é aceitar ficar um pouco vulnerável.", "Uma reflexão inspirada em Annette Baier"),
    ("Hoje, agradeça a alguém em quem você se apoia sem perceber. E cumpra um combinado pequeno, na hora marcada.", None),
    ("Nem toda confiança deve ser devolvida. Se alguém feriu você, se proteger é legítimo, e reconstruir leva tempo.", None),
    ("Cuidar do ar que se respira junto também é tarefa de cada um.", "Salve e envie a alguém de confiança."),
], "u15", """
Confiar é tão comum que quase não se vê.

A filósofa neozelandesa Annette Baier, no artigo Trust and Antitrust (1986), compara a confiança ao ar, que notamos quando fica escasso ou poluído, e a descreve como uma vulnerabilidade aceita diante da boa vontade do outro. Este carrossel é uma reflexão inspirada nessa ideia.

Se a desconfiança anda tomando conta de tudo, conversar com alguém seguro ou com um profissional também é cuidado.

Em quem você confia sem nunca ter dito isso?

Salve para lembrar e marque mentalmente essa pessoa: hoje é um bom dia para agradecer.

Reflexão autoral inspirada em Annette Baier, Trust and Antitrust.
""", ["#AnnetteBaier", "#Confianca", "#Etica", "#Relacoes", "#Vinculos", "#MulheresNaFilosofia", "#Promessas", "#TercaFeira", "#Gratidao", "#Combinados"], 6,
    R("Annette Baier (1929-2012)", "Trust and Antitrust, Ethics 96 (1986).",
      "https://r.jordan.im/download/epistemology/baier1986.pdf",
      "p. 234: notamos a confiança como notamos o ar, quando escasso ou poluído; p. 235: vulnerabilidade aceita à boa vontade do outro."))

single("2026-12-15", "John Ruskin", "o que é riqueza",
       "No fim do ano, vale contar o que deixou a vida mais viva, e não só o que ficou na conta.", "u15b", """
Riqueza pode ter outro nome.

O inglês John Ruskin, em Unto This Last (1860), sustenta que não há riqueza senão a vida. A frase da imagem é uma reflexão autoral inspirada nessa ideia, e não uma citação.

Conta apertada preocupa de verdade, e ninguém precisa fingir que não. Mas dá para somar, junto, um almoço demorado, um abraço, uma tarde sem relógio.

O que enriqueceu o seu 2026?

Salve para fazer essa conta com calma.

Frase autoral inspirada em Ruskin; não é citação literal.
""", ["#JohnRuskin", "#UntoThisLast", "#Riqueza", "#Gratidao", "#FimDeAno", "#Dezembro", "#TercaFeira", "#Balanco", "#PequenosPrazeres", "#OQueImporta"], 9,
       R("John Ruskin (1819-1900)", "Unto This Last (1860), ensaio IV, 'Ad Valorem'.",
         "https://gutenberg.org/cache/epub/36541/pg36541-images.html",
         "p. 195: não há riqueza senão a vida."))

# ===== QUA 16/12 — Noddings: cuidar do jeito do outro
car("2026-12-16", "Nel Noddings", "ajudar do jeito que o outro precisa", [
    ("Você ajuda do jeito que o outro precisa ou do jeito que você gostaria?", None),
    ("A amiga conta um problema e, em um minuto, já saiu conselho, plano e três soluções. Ela só queria ser ouvida.", None),
    ("A pressa de consertar às vezes é o nosso próprio desconforto pedindo para acabar logo.", None),
    ("Nel Noddings pensou o cuidado como receber o outro nos termos dele, com atenção inteira, sem colocar a gente no lugar.", "Uma reflexão inspirada em Nel Noddings"),
    ("Antes de sugerir, pergunte: você quer ideias, companhia ou ajuda prática? E respeite a resposta.", None),
    ("Quem cuida também cansa. Pedir revezamento e descansar não diminui o seu carinho.", None),
    ("Cuidar começa por escutar qual cuidado foi pedido.", "Salve para a próxima conversa difícil."),
], "u16", """
Nem todo desabafo é um pedido de solução.

Nel Noddings, filósofa da educação e da ética do cuidado, descreve o cuidar como um voltar-se inteiro para o outro, recebendo-o nos termos dele. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Uma pergunta simples resolve muito desencontro: como posso estar com você agora? E, se o peso for grande demais para uma pessoa só, buscar mais companhia ou ajuda profissional também é cuidado.

Quando alguém ajudou você do jeito certo?

Salve e envie a quem sabe escutar antes de aconselhar.

Reflexão autoral inspirada em Nel Noddings, Caring.
""", ["#NelNoddings", "#EticaDoCuidado", "#Cuidado", "#Escuta", "#Empatia", "#Amizade", "#MulheresNaFilosofia", "#QuartaFeira", "#Apoio", "#ConversasDificeis"], 0,
    R("Nel Noddings (1929-2022)", "Caring: A Feminine Approach to Ethics and Moral Education (1984).",
      "https://iep.utm.edu/care",
      "cuidar como engrossment: receber o cuidado nos seus próprios termos, resistindo a projetar-se sobre ele. A parte sobre descanso de quem cuida é interpretação autoral."))

single("2026-12-16", "Anne Conway", "ainda dá para melhorar",
       "Você não está pronto, e isso também é uma boa notícia: ainda há espaço para melhorar.", "u16b", """
Há dias em que a gente se trata como obra encerrada.

A filósofa inglesa Anne Conway, do século XVII, pensava que os seres criados são mutáveis e capazes de crescer em bondade. A frase da imagem é uma reflexão autoral inspirada nisso.

Melhorar não é linha reta, e um passo para trás não apaga o caminho.

Em que você está um pouco melhor do que há um ano?

Salve para lembrar num dia duro.

Frase autoral inspirada em Anne Conway; não é citação literal.
""", ["#AnneConway", "#Mudanca", "#Crescimento", "#Recomeco", "#MulheresNaFilosofia", "#SeculoXVII", "#QuartaFeira", "#BoaNoite", "#UmPassoDeCadaVez", "#Esperanca"], 3,
       R("Anne Conway (1631-1679)", "Principles of the Most Ancient and Modern Philosophy (publicado em 1690).",
         "https://plato.stanford.edu/entries/conway/",
         "seres criados são mutáveis e perfectíveis; podem aumentar em bondade (e também piorar)."))

# ===== QUI 17/12 — Illich: convivialidade
car("2026-12-17", "Ivan Illich", "ferramentas que aproximam", [
    ("As coisas que facilitam sua vida também aproximam você de alguém?", None),
    ("Cada um com a sua tela, a comida chega pronta, a música é escolhida sozinha. Tudo funciona, e a sala fica quieta.", None),
    ("Uma ferramenta pode ampliar o que você sabe fazer. Ou pode fazer tudo no seu lugar, até você esquecer como era.", None),
    ("Ivan Illich chamou de convivialidade a liberdade vivida na relação entre pessoas, com ferramentas que servem à criação de cada um.", "Uma reflexão inspirada em Ivan Illich"),
    ("Neste dezembro, faça uma coisa a quatro mãos: uma massa, um enfeite, um cartão. Vale ficar torto.", None),
    ("Não é preciso abandonar a tecnologia. A pergunta é quem está usando quem, e o que sobra para fazer junto.", None),
    ("Algumas lembranças nascem da farinha espalhada na mesa.", "Salve e convide alguém para fazer junto."),
], "u17", """
Facilidade é boa. Só não precisa ocupar o lugar do encontro.

Em A convivencialidade (1973), Ivan Illich defende ferramentas limitadas e responsáveis, que ampliem a ação criativa das pessoas e as relações entre elas. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Para quem vai passar as festas longe ou só: um telefonema, um grupo da comunidade ou um convite aceito já são companhia, e procurá-la também é cuidado.

O que você gostava de fazer junto quando criança?

Salve a ideia e envie a quem faria isso com você.

Reflexão autoral inspirada em Ivan Illich, A convivencialidade.
""", ["#IvanIllich", "#Convivialidade", "#FeitoAMao", "#Familia", "#Tecnologia", "#Telas", "#FazerJunto", "#QuintaFeira", "#Dezembro", "#Festas"], 6,
    R("Ivan Illich (1926-2002)", "Tools for Conviviality (1973).",
      "https://en.wikipedia.org/wiki/Tools_for_Conviviality",
      "convivialidade como liberdade individual realizada na interdependência pessoal; ferramentas responsavelmente limitadas."))

single("2026-12-17", "Ibn Miskawayh", "hábito e caráter",
       "A paciência que você admira pode começar hoje, do tamanho de uma resposta que espera um pouco.", "u17b", """
Ninguém acorda paciente de uma vez.

Ibn Miskawayh, filósofo persa que escreveu em árabe por volta do ano 1000, defendia em O refinamento do caráter que o caráter pode ser educado pelo treino e pelo costume. A frase da imagem é uma reflexão autoral inspirada nisso.

Em adulto custa mais, e tudo bem ir devagar.

Qual gesto pequeno você quer repetir esta semana?

Salve para lembrar de treinar.

Frase autoral inspirada em Miskawayh; não é citação literal.
""", ["#IbnMiskawayh", "#Miskawayh", "#Habitos", "#Carater", "#Paciencia", "#FilosofiaIslamica", "#QuintaFeira", "#BoaNoite", "#Pratica", "#Virtude"], 9,
       R("Ibn Miskawayh (c. 932-1030)", "Tahdhib al-akhlaq (O refinamento do caráter).",
         "https://muslimheritage.com/ethical-theory-education-ahmad-miskawayh/",
         "toda pessoa pode mudar; costume e treino influenciam o caráter; para o adulto é mais difícil."))

# ===== SEX 18/12 — Elisabeth: corpo e pensamento
car("2026-12-18", "Elisabeth da Boêmia", "o cansaço também pensa", [
    ("Às onze da noite, todo problema parece maior. Já reparou?", None),
    ("Você dormiu mal, pulou o almoço, está com dor. E mesmo assim cobra de si a mesma clareza de sempre.", None),
    ("A cabeça não trabalha solta no ar. Ela vive num corpo, numa casa, num mês cheio de contas e prazos.", None),
    ("Elisabeth da Boêmia lembrou a Descartes que o estado do corpo afeta o pensar, e que a razão também depende de condições.", "Uma reflexão inspirada em Elisabeth da Boêmia"),
    ("Antes de decidir algo grande, confira o básico: comi, dormi, respirei um pouco? Se não, anote e volte amanhã.", None),
    ("Há condições que você não controla. Não conseguir se animar nem sempre é falta de esforço.", None),
    ("Às vezes o primeiro passo para pensar melhor é deitar.", "Salve para reler numa noite pesada."),
], "u18", """
Nem todo pensamento sombrio da noite sobrevive a um café da manhã.

Nas cartas trocadas com Descartes nos anos 1640, a princesa Elisabeth da Boêmia observa que o mau estado do corpo afeta a capacidade de pensar, e que o uso da razão depende também das circunstâncias. Ela não reduz o pensamento ao corpo, e este carrossel é só uma reflexão inspirada nessa observação.

Se o cansaço ou o desânimo durarem, vale procurar um profissional de saúde. Pedir companhia também é cuidado.

O que muda em você quando dorme bem?

Salve e envie a quem anda exigindo demais de si.

Reflexão autoral inspirada em Elisabeth da Boêmia, correspondência com Descartes.
""", ["#ElisabethDaBoemia", "#Descartes", "#CorpoEMente", "#Cansaco", "#Descanso", "#Decisoes", "#MulheresNaFilosofia", "#SextaFeira", "#Sono", "#Limites"], 0,
    R("Elisabeth da Boêmia (1618-1680)", "Correspondência com Descartes (1643-1649).",
      "https://plato.stanford.edu/entries/elisabeth-bohemia/",
      "o mau estado do corpo afeta a capacidade de pensamento; a felicidade depende de condições para usar a razão; ela mantém a autonomia do pensamento."))

single("2026-12-18", "Michel de Certeau", "o caminho que é seu",
       "O mesmo caminho de sempre pode virar seu quando você escolhe onde parar e o que olhar.", "u18b", """
Há um mapa oficial da cidade e há o seu.

Michel de Certeau, em A invenção do cotidiano (1980), mostra que quem caminha usa a cidade a seu modo, com atalhos e desvios que o planejamento não determina por inteiro. A frase da imagem é uma reflexão autoral inspirada nisso.

Qual esquina do seu trajeto só tem graça para você?

Salve para lembrar de olhar para os lados.

Frase autoral inspirada em Certeau; não é citação literal.
""", ["#MichelDeCerteau", "#AInvencaoDoCotidiano", "#Caminhar", "#Cotidiano", "#Cidade", "#Atalhos", "#SextaFeira", "#BoaNoite", "#Passeio", "#Detalhes"], 3,
       R("Michel de Certeau (1925-1986)", "L'invention du quotidien (1980), 'Caminhadas pela cidade'.",
         "https://en.wikipedia.org/wiki/The_Practice_of_Everyday_Life",
         "o caminhante se move de modo tático, nunca determinado por inteiro pelos planos; usa atalhos. Fonte: resumo enciclopédico."))

# ===== SÁB 19/12 — Bacon: amizade
car("2026-12-19", "Francis Bacon", "dividir o peso e a alegria", [
    ("Para quem você conta a notícia boa primeiro?", None),
    ("Aconteceu algo ótimo, ou algo horrível, e você guarda. Não quer incomodar, todo mundo está ocupado com dezembro.", None),
    ("Guardado, o susto cresce. E a alegria que ninguém ouve parece que passa mais depressa.", None),
    ("Francis Bacon escreveu que partilhar com um amigo aumenta as alegrias e reparte as tristezas.", "Uma reflexão inspirada em Francis Bacon"),
    ("Escolha uma pessoa hoje e conte uma coisa: uma pequena vitória ou uma preocupação. Pode começar por mensagem.", None),
    ("Se não vier ninguém à cabeça, não é sentença. Grupos, vizinhos e profissionais também são portas, e bater nelas é cuidado.", None),
    ("Algumas coisas ficam mais leves só por terem sido ditas.", "Salve e envie a quem escuta você."),
], "u19", """
Contar não resolve tudo, mas muda o peso.

No ensaio Da amizade, o inglês Francis Bacon (1561-1626) observa que partilhar com um amigo aumenta as alegrias e divide as tristezas pela metade. Este carrossel é uma reflexão inspirada nessa passagem, sem citação literal.

Se a solidão está pesada nestas festas, procurar companhia ou ajuda profissional também é cuidado.

Qual notícia sua está esperando um ouvido?

Salve e envie a quem você quer ter por perto.

Reflexão autoral inspirada em Francis Bacon, Ensaios, "Da amizade".
""", ["#FrancisBacon", "#DaAmizade", "#Amizade", "#Amigos", "#Partilha", "#Solidao", "#Desabafo", "#Sabado", "#FimDeSemana", "#Festas"], 6,
    R("Francis Bacon (1561-1626)", "Essays, XXVII, 'Of Friendship'.",
      "https://gutenberg.org/cache/epub/575/pg575-images.html",
      "partilhar com um amigo duplica as alegrias e reduz as dores à metade (trecho confirmado só por resumo da ferramenta; por isso sem aspas)."))

single("2026-12-19", "Kwasi Wiredu", "combinar sem concordar em tudo",
       "Na mesa de fim de ano, dá para combinar o que fazer sem precisar pensar igual.", "u19b", """
Família grande, opiniões maiores ainda.

O filósofo ganês Kwasi Wiredu defendeu o consenso construído no diálogo, em que se pode chegar a um acordo sobre o que fazer sem acordo sobre tudo aquilo em que se acredita. A frase da imagem é uma reflexão autoral inspirada nisso.

E onde há desrespeito, sair da mesa também é um limite válido.

Que combinado deixaria a sua ceia mais leve?

Salve antes de começar o debate.

Frase autoral inspirada em Wiredu; não é citação literal.
""", ["#KwasiWiredu", "#Consenso", "#FilosofiaAfricana", "#Dialogo", "#Familia", "#CeiaDeNatal", "#Sabado", "#BoaNoite", "#Limites", "#Convivencia"], 9,
       R("Kwasi Wiredu (1931-2022)", "Democracy by Consensus.",
         "https://socialism.mayfirst.org/node/236",
         "compromisso reconhecido por todos como o que se deve fazer nas circunstâncias, sem compromisso sobre o que é certo; o diálogo é condição do consenso. A aplicação à ceia é interpretação autoral."))

# ===== DOM 20/12 — Boff: cuidado
car("2026-12-20", "Leonardo Boff", "cuidado no dia a dia", [
    ("O que na sua casa está pedindo cuidado em silêncio?", None),
    ("A planta murcha, a mensagem sem resposta, a consulta adiada. Você vê, promete que depois, e o depois vai ficando.", None),
    ("Fazer muito não é o mesmo que cuidar. Dá para correr o dia inteiro sem encostar de verdade em nada.", None),
    ("Para Leonardo Boff, o cuidado faz parte da própria essência humana. Mais que um ato, é uma atitude.", "Uma reflexão inspirada em Leonardo Boff"),
    ("Hoje, escolha um só: regar, ligar, marcar, consertar. Faça sem pressa e sem plateia.", None),
    ("E inclua você na lista. Não dá para cuidar de tudo, e pedir que dividam também faz parte.", None),
    ("Onde há cuidado, mesmo pequeno, a casa respira.", "Salve para começar a semana com um gesto."),
], "u20", """
Domingo é um bom dia para olhar em volta sem cobrança.

O brasileiro Leonardo Boff, em Saber cuidar (1999), apresenta o cuidado como um modo de ser essencial do humano, uma atitude e não apenas um ato isolado. Este carrossel é uma reflexão inspirada nessa ideia, e não uma citação literal.

Se cuidar de alguém tem pesado demais, procurar quem divida a tarefa, ou ajuda profissional, também é cuidado.

Qual gesto pequeno cabe no seu domingo?

Salve e envie a quem vive cuidando dos outros.

Reflexão autoral inspirada em Leonardo Boff, Saber cuidar.
""", ["#LeonardoBoff", "#SaberCuidar", "#Cuidado", "#FilosofiaBrasileira", "#Casa", "#Plantas", "#Domingo", "#DomingoDeReflexao", "#Gestos", "#Autocuidado"], 0,
    R("Leonardo Boff (1938-)", "Saber cuidar: ética do humano (1999).",
      "https://scielosp.org/pdf/csc/2020.v25n2/392-392/pt",
      "editorial do próprio Boff: o cuidado pertence à essência do humano; cuidar não é um ato, mas uma atitude permanente."))

single("2026-12-20", "Rubem Alves", "escutar por dentro",
       "Escutar é deixar a resposta descansar um pouco, até a fala do outro chegar inteira.", "u20b", """
Todo mundo quer falar, e nas festas mais ainda.

Na crônica Escutatória, Rubem Alves sugere que ouvir pede silêncio também por dentro, sem a resposta já pronta. A frase da imagem é uma reflexão autoral inspirada nisso.

E se for você quem precisa ser ouvido, pedir esse tempo a alguém também é cuidado.

Quem escuta você desse jeito?

Salve e envie a essa pessoa.

Frase autoral inspirada em Rubem Alves; não é citação literal.
""", ["#RubemAlves", "#Escutatoria", "#Escuta", "#Silencio", "#Cronica", "#LiteraturaBrasileira", "#Domingo", "#BoaNoite", "#Conversa", "#Pausa"], 3,
       R("Rubem Alves (1933-2014)", "Crônica 'Escutatória'.",
         "https://blogs.correiobraziliense.com.br/dad/escutatoria/",
         "ouvir pede silêncio dentro; falar logo em seguida desrespeita. Fonte: reprodução em blog de jornal."))
