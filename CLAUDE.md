# Demos Brothers Code

Sites de demonstração (uma página cada) que a Brothers Code mostra a negócios locais sem site.
Publicados com GitHub Pages a partir do branch `main`, pasta raiz:
`https://brotherscodepro.github.io/demos/<slug>/`

A demo é a primeira coisa que o dono do negócio vê da Brothers Code. Quando a abre tem de pensar
"isto é a minha casa", e não "isto é um modelo com o meu nome". Mais vale uma demo muito bonita e bem
acabada do que três razoáveis: usa o tempo que for preciso.

## Regras fixas
- Cada demo vive em `<slug>/index.html` (slug em minúsculas, sem acentos, com hífens: `barbearia-patricia-martins`).
- Um só ficheiro HTML autossuficiente: CSS e JS inline, sem frameworks nem build. Pode usar Google Fonts.
- Mobile-first, rápido, em português de Portugal.
- Só informação pública e verificada do negócio. O que não se souber fica como exemplo claramente marcado
  (ex.: "Preço exemplo"), nunca inventado como se fosse real. Nunca inventes opiniões de clientes, números,
  prémios nem anos de casa.
- Fotos: NÃO usar fotos do negócio tiradas do Google, Instagram ou Facebook. Usar desenhos próprios
  do tipo de negócio, ou as fotos que o André anexar (ficam em `<slug>/img/`).
- Rodapé: "Demonstração criada pela Brothers Code · brotherscode.pro" e `<meta name="robots" content="noindex">`.
- Imagem do link: `<slug>/img/partilha.jpg`, com 1200×630 e até 200 KB. Aparece quando o André manda o link numa
  mensagem, por isso é o que o dono vê ainda antes de abrir a página. Faz-se com o desenho do topo da própria página e o
  nome do negócio bem legível, sem botões nem "aberto agora". No `<head>` vão `og:title`, `og:description` ("Demonstração
  de site criada pela Brothers Code."), `og:url`, `og:image` (endereço completo), `og:image:width`, `og:image:height`,
  `og:image:alt` e `twitter:card`, como nas demos que já existem.
- Atualizar a lista em `index.html` da raiz com o novo demo.

## Como se faz uma demo

### 1. Conhecer o negócio
Além da morada, horário, telefone, serviços e preços, procura o que o torna diferente: o sítio, o ofício,
o que as pessoas lá vão buscar, como fala com os clientes. Se o André anexou fotos, estuda-as com calma:
as cores da fachada, as letras do letreiro, os materiais, os objetos. É daí que sai o desenho da página,
mesmo que a foto não apareça.

### 2. Decidir o desenho antes de escrever código
1. Carrega a skill de design com a ferramenta `Skill` (`anthropic-skills:frontend-design`), se existir na
   sessão, e segue-a. Se disser alguma coisa diferente deste ficheiro, vale este ficheiro.
2. Abre as demos que já existem (`python3 ferramentas/ver.py <slug>` tira-lhes o retrato). A nova não pode
   repetir delas o par de letras, as cores, a composição do topo nem a forma e a ordem das secções.
3. Escreve para ti um plano curto:
   - **A ideia**: uma só, que a pessoa vá lembrar no dia seguinte, tirada daquele negócio. Exemplos do género
     (não são para copiar): numa florista, a página é a banca e muda com a estação; numa oficina, os preços são
     a folha de obra pendurada na parede; numa pastelaria, a montra enche-se à medida que se desce.
   - **Cores**: 4 a 6, tiradas do sítio ou do produto, e não "escuro com dourado" ou "creme com terracota" por defeito.
   - **Letras**: 1 ou 2 do Google Fonts, com acentos portugueses, que façam lembrar o letreiro ou o ofício.
   - **Secções**: o que cada uma responde e porque tem aquela forma. O menu de uma tasca, a tabela de uma
     barbearia e os tratamentos de uma clínica não se mostram da mesma maneira.
4. Prova dos nove: tapa o nome. Se a página pudesse ser de outro negócio do mesmo ramo, a ideia ainda não chega.

Guarda a ideia numa linha, num comentário no topo do HTML (`<!-- Ideia: ... -->`), para as próximas não repetirem.

### 3. Construir
- **Topo**: é onde se gasta a ousadia. Um desenho feito para aquele negócio (SVG, canvas ou CSS), com luz, volume
  e um movimento lento e natural ligado ao que lá se faz, ou a foto do André em grande e bem tratada. O resto da
  página é calmo e arrumado.
- **Desenhos bem feitos ou nada**: formas com proporção, sombra e pormenor. Se depois de o veres parecer tosco,
  refaz ou troca por uma solução mais simples que fique bonita.
- **Movimento**: sem saltos ao repetir, parado quando está fora do ecrã e com `prefers-reduced-motion`, e sem
  tapar nem atrapalhar a leitura.
- **Primeiro ecrã no telemóvel**: nome, o que é, onde fica, se está aberto agora e o botão para ligar ou WhatsApp.
- **Informação útil sempre à mão**: "aberto agora" calculado na hora de Lisboa, dia de hoje destacado no horário,
  mapa (iframe do Google Maps com `?q=<morada>&output=embed`), preços se forem conhecidos, telefone que liga ao tocar.
- **Texto**: frases curtas e concretas, com o que se confirmou, no tom daquela casa. Nada de frases feitas
  ("de excelência", "paixão pelo que fazemos", "como deve ser", "sem surpresas").
- **Fotos do André**: bem recortadas, nunca maiores do que o tamanho delas, comprimidas (até 200 KB), com `alt`.
- **Nada de sinais de modelo**: etiqueta pequena em maiúsculas por cima de cada título; uma palavra do título de
  outra cor; fila de caixinhas com números; tudo em cartões iguais de cantos redondos com sombra; secções a
  alternar claro e escuro; emojis a fazer de ícones; manchas de gradiente a enfeitar; todas as secções a entrar
  com o mesmo efeito; faixas de palavras a correr.

### 4. Ver e corrigir (obrigatório)
```
python3 ferramentas/ver.py <slug>
```
Tira o retrato da página no telemóvel e no PC e aponta problemas técnicos. Abre TODAS as folhas com a ferramenta
`Read` e olha como um cliente exigente:
- A ideia percebe-se logo? O desenho está bonito ou parece tosco?
- Há alguma coisa com ar de colada, com um corte ou uma borda à vista, torta, encostada ou por cima de outra?
- Lê-se tudo bem, mesmo por cima do desenho? As margens e os espaços batem certo?
- No telemóvel parece pensado para o telemóvel, ou é o PC espremido?
- Há zonas vazias, repetidas ou que ninguém ia sentir falta?

Aponta as cinco piores coisas, corrige-as e volta a ver. No mínimo duas voltas, e continua enquanto houver
alguma coisa que não mostrarias com orgulho.

### 5. Só está pronta quando
- `ver.py` não aponta problemas (o mapa pode aparecer vazio aqui, é normal);
- passaste pelas folhas todas depois da última alteração;
- todos os factos têm fonte ou estão marcados como exemplo;
- a imagem do link está feita, abriste-a para ver se está bonita e o endereço dela responde no site publicado;
- o rodapé, o `noindex` e a lista da raiz estão feitos.

## Alterar uma demo que já existe
Muda só o que foi pedido, no mesmo estilo, e corre o passo 4 pelo menos uma vez antes de entregar.
Se o topo da página mudar, refaz também a imagem do link.
