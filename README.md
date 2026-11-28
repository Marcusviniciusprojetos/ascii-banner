# Terminal Profile Banner 🎨

### 🖥️ Prévia no Terminal

```text

              ▄▄██████████████▄▄
          ▄████████████████████████▄
       ▄██████████████████████████████▄
     ▄██████████▀▀          ▀▀██████████▄
    ███████████ ▄███          ▀███████████
  ▄████████████  ▀▀▀           ████████████▄
 ▄█████████████████████        █████████████▄
 ███████▀▀                     ██   ▀▀███████
███████▀                       ██     ▀███████        Marcus Vinicius
███████                       ▄█▀      ███████        ────────────────────────────────────────────────────
██████           ▄▄▄▄▄▄▄▄▄▄▄▄██▀       ▀██████        Focus:    Software & Backend Engineering
██████▄       ▄██▀▀▀▀▀▀▀▀▀▀▀▀           ██████        Stack:    Python, Go, SQL, Cloud & Linux
███████      ▄█▀                       ███████        GitHub:   https://github.com
███████▄     ██                       ▄███████        LinkedIn: https://linkedin.com
 ███████▄▄▄▄▄██        ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄███████
 ▀█████████████        ▀▀▀▀▀▀▀▀█████████████▀         ● ● ● ● ●
  ▀████████████           ▄█▄  ████████████▀
    ███████████▄          ███▀▄███████████
     ▀███████████▄▄        ▄▄███████████▀
       ▀██████████████████████████████▀
          ▀████████████████████████▀
              ▀▀██████████████▀▀

```

> **Nota sobre a visualização no GitHub:** Ao abrir os arquivos `.txt` diretamente pelo navegador aqui no GitHub, o desenho pode parecer levemente desalinhado devido à fonte padrão da página web. Ao clonar o repositório e executar no seu terminal (que utiliza fonte monoespaçada), a arte será exibida 100% simétrica e alinhada.


> *"Tudo começou com uma vontade pessoal: eu queria personalizar a tela inicial do meu terminal para deixá-lo com a minha cara e com um visual mais profissional, mas percebi que alinhar artes ASCII manualmente e configurar cores dava muito trabalho. Decidi transformar essa solução em uma ferramenta simples, rápida e intuitiva para que qualquer pessoa consiga personalizar o próprio terminal em segundos — sem precisar mexer em código."*

Inspirado em ferramentas clássicas como *Neofetch* e *Fastfetch*, este é um projeto leve, modular e de código aberto em Python que transforma o seu terminal em um **cartão de visitas digital moderno**. Ele permite converter suas próprias imagens (`.jpg`, `.png`, `.webp`, `.bmp`) em arte ASCII de alta definição usando sub-pixels (`▀`, `▄`, `█`) — ou utilizar qualquer arte pronta da internet —, cuidando automaticamente de **colorir, alinhar e centralizar** tudo ao lado das suas informações profissionais, stacks e links.


---

## 📂 Estrutura do Projeto

```text
ascii-banner/
├── imagens/
│   └── exemplo.png   # Imagem de exemplo inclusa (coloque suas imagens aqui)
├── ascii_logos/
│   └── exemplo.txt   # Exemplo já convertido (sua biblioteca de artes .txt)
├── config.txt        # Arquivo de configuração (edite aqui sua cor, logo e dados!)
├── gerar_ascii.bat   # Atalho para converter imagens (Windows)
├── gerar_ascii.sh    # Atalho para converter imagens (Linux / macOS)
├── generator.py      # Conversor em lote de alta definição ('imagens/' -> 'ascii_logos/')
└── banner.py         # Script principal que exibe o banner centralizado no terminal
```

---

## ✨ Funcionalidades

- **Configuração Sem Mexer em Código (`config.txt`):** Altere sua cor, a arte ASCII e seus dados profissionais editando um arquivo de texto simples, sem risco de quebrar o script Python.
- **Cartão de Visitas Profissional no Terminal:** Exiba seu nome, área de atuação (`Focus`), tecnologias principais (`Stack`) e links sociais (`GitHub`, `LinkedIn`, portfólio, etc.) de forma elegante.
- **Conversor de Imagens em Alta Definição:** Utiliza sub-pixels Unicode (`▀`, `▄`, `█`) para dobrar a resolução vertical e detecta automaticamente a cor de fundo da imagem para removê-lo com precisão.
- **Alinhamento Automático:** Não importa o tamanho ou largura da arte ASCII escolhida, o `banner.py` padroniza tudo automaticamente para nunca entortar o texto ao lado.
- **Centralização Dinâmica:** Detecta a largura atual da janela do seu terminal e centraliza todo o banner na tela.
- **22 Cores Prontas + Suporte a `#HEX`:** Basta escrever o nome da cor desejada (ex: `azul`, `roxo`, `preto`) ou colar qualquer código hexadecimal.

---

## 📋 Pré-requisitos

- **Python 3** instalado no seu sistema.
- Um terminal moderno com suporte a cores TrueColor / ANSI (padrão no Windows Terminal, Linux e macOS).
- *(Opcional)* **Pillow** — apenas se for utilizar o conversor de imagens (`generator.py`):
  ```bash
  pip install pillow
  ```

> 🛠️ **Dica para Devs (Ajuste de Tamanho e Nitidez):** Por padrão, o conversor gera artes com **22 linhas de altura** (o equivalente a 44 pixels verticais usando sub-pixels), que é o equilíbrio ideal para a maioria das telas. Caso queira uma imagem maior e com ainda mais detalhes (ou mais compacta), abra o arquivo `generator.py` e altere o valor de `height=22` na linha `art = image_to_ascii(input_path, height=22)`.


---

## 🚀 Como usar

1. **Clone o repositório e entre na pasta:**
   ```bash
   git clone https://github.com/Marcusviniciusprojetos/ascii-banner.git
   cd ascii-banner
   ```

2. **Execute o banner:**
   ```bash
   python3 banner.py
   ```
   *(No Windows, utilize `python banner.py`)*

---

## 🎨 Como escolher ou criar a sua arte ASCII

Todas as artes ficam salvas como arquivos `.txt` dentro da pasta **`ascii_logos/`**. Escolha **uma** das duas opções abaixo:

### Opção 1: Converter uma imagem sua (`.jpg`, `.png`, `.webp`, `.bmp`)
Ideal se você quer transformar um logotipo, ícone ou foto em arte ASCII de alta definição:

1. Coloque suas imagens dentro da pasta **`imagens/`**.
2. Execute o conversor:
   - **Windows:** Dê dois cliques em **`gerar_ascii.bat`** *(ou rode `python generator.py` no terminal)*.
   - **Linux / macOS:** Execute **`gerar_ascii.sh`** *(ou rode `python3 generator.py` no terminal)*.
3. O script vai converter todas as imagens e salvar um arquivo `.txt` correspondente dentro da pasta **`ascii_logos/`**.

---

### Opção 2: Usar uma arte pronta da internet (Sem instalar `Pillow`)
Ideal se você não quer converter imagens e prefere copiar letras estilizadas ou desenhos prontos:

1. Gere ou copie a arte em sites gratuitos como [patorjk.com](https://patorjk.com) ou [asciiart.eu](https://asciiart.eu).
2. Crie um novo arquivo `.txt` dentro da pasta **`ascii_logos/`** (por exemplo: `minha_arte.txt`).
3. Cole a arte dentro desse arquivo e salve *(como é um arquivo `.txt`, você visualiza o desenho exatamente como ele é, sem perder espaços ou alinhamento)*.

> 💡 **Dica:** A pasta `ascii_logos/` funciona como a sua biblioteca pessoal. Se quiser remover alguma arte que não usa mais, basta apagar o `.txt` correspondente lá dentro.

---

## ⚙️ Como personalizar o banner (`config.txt`)

Abra o arquivo **`config.txt`** em qualquer editor de texto e preencha os campos após o sinal de `=` — você **não precisa abrir nem alterar nenhum arquivo `.py`**:

### 1. Aponte a arte escolhida (`ARQUIVO_LOGO`)
Escreva o nome exato do arquivo `.txt` que está dentro da pasta `ascii_logos/`:

```ini
ARQUIVO_LOGO = exemplo.txt
```

### 2. Escolha a cor (`COR_DA_LOGO`)
Digite **qualquer código Hexadecimal** (ex: `COR_DA_LOGO = #FF007F`) ou escolha um dos **22 nomes prontos** abaixo:

| Nome da Cor | Prévia | Código | Nome da Cor | Prévia | Código |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `vermelho` | ![](https://img.shields.io/badge/-%20-D62839?style=flat-square) | `#D62839` | `ciano` | ![](https://img.shields.io/badge/-%20-06B6D4?style=flat-square) | `#06B6D4` |
| `carmesim` | ![](https://img.shields.io/badge/-%20-DC143C?style=flat-square) | `#DC143C` | `azul_claro` | ![](https://img.shields.io/badge/-%20-38BDF8?style=flat-square) | `#38BDF8` |
| `coral` | ![](https://img.shields.io/badge/-%20-FF6B6B?style=flat-square) | `#FF6B6B` | `azul` | ![](https://img.shields.io/badge/-%20-2563EB?style=flat-square) | `#2563EB` |
| `laranja` | ![](https://img.shields.io/badge/-%20-EA580C?style=flat-square) | `#EA580C` | `indigo` | ![](https://img.shields.io/badge/-%20-4F46E5?style=flat-square) | `#4F46E5` |
| `dourado` | ![](https://img.shields.io/badge/-%20-F59E0B?style=flat-square) | `#F59E0B` | `roxo` | ![](https://img.shields.io/badge/-%20-9333EA?style=flat-square) | `#9333EA` |
| `amarelo` | ![](https://img.shields.io/badge/-%20-EAB308?style=flat-square) | `#EAB308` | `violeta` | ![](https://img.shields.io/badge/-%20-8B5CF6?style=flat-square) | `#8B5CF6` |
| `lima` | ![](https://img.shields.io/badge/-%20-84CC16?style=flat-square) | `#84CC16` | `magenta` | ![](https://img.shields.io/badge/-%20-D946EF?style=flat-square) | `#D946EF` |
| `verde` | ![](https://img.shields.io/badge/-%20-16A34A?style=flat-square) | `#16A34A` | `rosa` | ![](https://img.shields.io/badge/-%20-EC4899?style=flat-square) | `#EC4899` |
| `esmeralda` | ![](https://img.shields.io/badge/-%20-10B981?style=flat-square) | `#10B981` | `branco` | ![](https://img.shields.io/badge/-%20-F8FAFC?style=flat-square) | `#F8FAFC` |
| `menta` | ![](https://img.shields.io/badge/-%20-34D399?style=flat-square) | `#34D399` | `cinza` | ![](https://img.shields.io/badge/-%20-94A3B8?style=flat-square) | `#94A3B8` |
| `turquesa` | ![](https://img.shields.io/badge/-%20-14B8A6?style=flat-square) | `#14B8A6` | `preto` | ![](https://img.shields.io/badge/-%20-1E293B?style=flat-square) | `#1E293B` |

### 3. Monte seu Cartão Profissional
Preencha os campos do **`config.txt`** com as suas informações para deixar o terminal com cara de portfólio profissional (ótimo para gravações de tela, lives e apresentações):

- **`NOME`:** Seu nome completo ou apelido dev.
- **`FOCUS`:** Sua especialidade ou cargo (ex: `Backend Engineering`, `Full-Stack Developer`, `DevOps & Cloud`).
- **`STACK`:** Suas principais linguagens, frameworks e ferramentas (ex: `Python, Go, Docker, PostgreSQL, AWS`).
- **`GITHUB` e `LINKEDIN`:** Seus perfis profissionais.

*(Dica: Se quiser adicionar mais linhas ao cartão — como **Portfólio**, **E-mail** ou **Sistema Operacional** — basta adicionar uma nova linha na lista `info` dentro da função `show_banner()` no `banner.py`, seguindo o padrão `f"{BOLD}Campo:{RESET} {LIGHT_GRAY}Valor{RESET}"`).*

---

## 💡 Deixar fixo ao abrir o terminal (Opcional)

Se quiser que o seu banner apareça automaticamente toda vez que você abrir uma nova janela do terminal (Linux ou macOS), adicione o comando de execução no final do seu arquivo `~/.bashrc` ou `~/.zshrc`:

```bash
python3 /caminho/completo/para/o/arquivo/banner.py
```

### 🔧 Solução de Problemas (`No such file or directory`)
Se você mover a pasta do projeto de lugar ou renomear o arquivo depois de configurar o terminal e aparecer o erro `python3: can't open file ... [Errno 2] No such file or directory`, basta atualizar o caminho no seu arquivo de configuração:

- **No Bash (`~/.bashrc`):**
  ```bash
  nano ~/.bashrc
  ```
  Atualize a linha final com o caminho novo do `banner.py` (ou apague a linha para remover), salve (`Ctrl+O`, `Enter`, `Ctrl+X`) e recarregue com `source ~/.bashrc`.

- **No Zsh (`~/.zshrc`):**
  ```bash
  nano ~/.zshrc
  ```
  Atualize a linha final, salve e recarregue com `source ~/.zshrc`.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O projeto foi construído em **Python 3** com foco em leveza e zero dependências no núcleo principal:

### Bibliotecas Nativas (`banner.py` e `generator.py`)
- **`re` (Regular Expressions):** Utilizada para filtrar códigos de escape de cor ANSI (`\033[...]`) e calcular o tamanho real visível dos caracteres na tela, garantindo o alinhamento exato.
- **`shutil`:** Responsável por consultar dinamicamente as dimensões (largura em colunas) da janela do terminal para centralizar o banner automaticamente.
- **`os`:** Utilizada para navegar entre diretórios, ler o `config.txt` e gerenciar caminhos de forma multiplataforma (Windows, Linux e macOS).

### Biblioteca Externa (`generator.py` — Opcional)

- **`Pillow` (`PIL`):** Utilizada exclusivamente no conversor de imagens para leitura de pixels RGBA, detecção automática da cor de fundo e redimensionamento de alta qualidade (`LANCZOS`).

---

## 🤝 Contribuição

Este é um projeto *open source*! Sinta-se à vontade para fazer um *Fork*, sugerir melhorias, criar novos temas de cores ou abrir um *Pull Request*.

## 📄 Licença

Este projeto está sob a **Licença MIT** — o que significa que você tem total liberdade para usar, copiar, modificar e distribuir este código em projetos pessoais ou comerciais.

