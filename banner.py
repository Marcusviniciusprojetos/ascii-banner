import os
import re
import shutil

ANSI_ESCAPE = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")

def visible_len(text: str) -> int:
    """Calcula o tamanho real do texto na tela ignorando códigos de cor ANSI."""
    return len(ANSI_ESCAPE.sub("", text))

NAMED_COLORS = {
    "vermelho":   "#D62839",
    "carmesim":   "#DC143C",
    "coral":      "#FF6B6B",
    "laranja":    "#EA580C",
    "dourado":    "#F59E0B",
    "amarelo":    "#EAB308",
    "lima":       "#84CC16",
    "verde":      "#16A34A",
    "esmeralda":  "#10B981",
    "menta":      "#34D399",
    "turquesa":   "#14B8A6",
    "ciano":      "#06B6D4",
    "azul_claro": "#38BDF8",
    "azul":       "#2563EB",
    "indigo":     "#4F46E5",
    "roxo":       "#9333EA",
    "violeta":    "#8B5CF6",
    "magenta":    "#D946EF",
    "rosa":       "#EC4899",
    "branco":     "#F8FAFC",
    "cinza":      "#94A3B8",
    "preto":      "#1E293B",
}

def load_config() -> dict[str, str]:
    """Lê as configurações do arquivo 'config.txt'."""
    config = {
        "COR_DA_LOGO": "vermelho",
        "ARQUIVO_LOGO": "exemplo.txt",
        "NOME": "Marcus Vinicius",
        "FOCUS": "Software & Backend Engineering",
        "STACK": "Python, Go, SQL, Cloud & Linux",
        "GITHUB": "https://github.com",
        "LINKEDIN": "https://linkedin.com",
    }
    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, "config.txt")

    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                config[key.strip().upper()] = value.strip()

    return config

def load_logo(filename: str) -> str:
    """Lê o arquivo .txt escolhido dentro da pasta 'ascii_logos/'."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "ascii_logos", filename.strip())

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Arquivo '{filename}' não encontrado dentro da pasta 'ascii_logos/'."
        )

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def resolve_colors(color_input: str) -> tuple[str, str]:
    """Converte nome da cor ou código #HEX em códigos ANSI principal e secundário."""
    hex_code = NAMED_COLORS.get(color_input.strip().lower(), color_input.strip())
    hex_code = hex_code.lstrip("#")

    if len(hex_code) == 6:
        try:
            r, g, b = int(hex_code[0:2], 16), int(hex_code[2:4], 16), int(hex_code[4:6], 16)
        except ValueError:
            r, g, b = 214, 40, 57
    else:
        r, g, b = 214, 40, 57

    r_light = min(255, int(r + (255 - r) * 0.35))
    g_light = min(255, int(g + (255 - g) * 0.35))
    b_light = min(255, int(b + (255 - b) * 0.35))

    return f"\033[38;2;{r};{g};{b}m", f"\033[38;2;{r_light};{g_light};{b_light}m"

def show_banner() -> None:
    BOLD = "\033[1m"
    LIGHT_GRAY = "\033[37m"
    DIM_GRAY = "\033[90m"
    RESET = "\033[0m"

    cfg = load_config()
    primary, secondary = resolve_colors(cfg["COR_DA_LOGO"])

    palette = (
        f"{primary}● "
        f"{secondary}● "
        f"\033[97m● "
        f"\033[37m● "
        f"\033[90m●{RESET}"
    )
    logo_lines = load_logo(cfg["ARQUIVO_LOGO"]).splitlines()
    if logo_lines and not logo_lines[0].strip():
        logo_lines.pop(0)
    if logo_lines and not logo_lines[-1].strip():
        logo_lines.pop()

    logo = [f"{primary}{line}{RESET}" for line in logo_lines]

    info = [
        "",
        "",
        f"{BOLD}{cfg['NOME']}{RESET}",
        f"{DIM_GRAY}{'─' * 52}{RESET}",
        f"{BOLD}Focus:{RESET}    {LIGHT_GRAY}{cfg['FOCUS']}{RESET}",
        f"{BOLD}Stack:{RESET}    {LIGHT_GRAY}{cfg['STACK']}{RESET}",
        f"{BOLD}GitHub:{RESET}   {LIGHT_GRAY}{cfg['GITHUB']}{RESET}",
        f"{BOLD}LinkedIn:{RESET} {LIGHT_GRAY}{cfg['LINKEDIN']}{RESET}",
        "",
        palette,
    ]

    if len(logo) < len(info):
        pad_top = (len(info) - len(logo)) // 2
        logo = ([""] * pad_top) + logo

    logo_width = max((visible_len(line) for line in logo), default=0)
    logo = [line + " " * (logo_width - visible_len(line)) for line in logo]

    max_lines = max(len(logo), len(info))
    logo += [" " * logo_width] * (max_lines - len(logo))
    info += [""] * (max_lines - len(info))

    combined_lines = [f"{l_line}    {i_line}" for l_line, i_line in zip(logo, info)]
    max_width = max(visible_len(line) for line in combined_lines)

    term_width = shutil.get_terminal_size((80, 24)).columns
    left_padding = " " * max(0, (term_width - max_width) // 2)

    print("\n")
    for line in combined_lines:
        print(f"{left_padding}{line}")
    print("\n")

if __name__ == "__main__":
    show_banner()
