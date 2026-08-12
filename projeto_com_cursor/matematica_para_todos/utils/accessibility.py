"""
Estilos CSS e configurações de acessibilidade visual.
"""

FONT_SIZES = {
    "Normal": 18,
    "Grande": 24,
    "Muito grande": 30,
}

# Paleta acessível (evita verde x vermelho como única distinção)
COLORS = {
    "primary": "#0072B2",
    "secondary": "#56B4E9",
    "accent": "#E69F00",
    "highlight": "#F0E442",
    "text": "#000000",
    "background": "#FFFFFF",
    "correct_bg": "#0072B2",
    "correct_border": "#004080",
    "wrong_bg": "#E69F00",
    "wrong_border": "#B37D00",
    "card_bg": "#F8FAFC",
    "button_bg": "#56B4E9",
    "button_hover": "#0072B2",
}

HIGH_CONTRAST_COLORS = {
    "primary": "#FFFFFF",
    "secondary": "#FFFF00",
    "accent": "#00FFFF",
    "highlight": "#FFFF00",
    "text": "#FFFFFF",
    "background": "#000000",
    "correct_bg": "#0000FF",
    "correct_border": "#FFFFFF",
    "wrong_bg": "#FF8800",
    "wrong_border": "#FFFFFF",
    "card_bg": "#1A1A1A",
    "button_bg": "#333333",
    "button_hover": "#555555",
}


def get_font_size_px(font_size_label: str) -> int:
    """Retorna o tamanho da fonte em pixels."""
    return FONT_SIZES.get(font_size_label, FONT_SIZES["Normal"])


def get_colors(high_contrast: bool) -> dict:
    """Retorna a paleta de cores conforme o modo de contraste."""
    return HIGH_CONTRAST_COLORS if high_contrast else COLORS


def get_accessibility_css(font_size_label: str, high_contrast: bool) -> str:
    """
    Gera CSS global para a aplicação com suporte a tamanho de fonte
    e modo alto contraste.
    """
    base_font = get_font_size_px(font_size_label)
    title_font = base_font + 12
    subtitle_font = base_font + 4
    button_font = base_font + 2
    small_font = max(base_font - 2, 14)
    colors = get_colors(high_contrast)

    border_width = "3px" if high_contrast else "2px"
    button_border = "#FFFFFF" if high_contrast else colors["primary"]

    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Nunito', sans-serif !important;
            font-size: {base_font}px !important;
        }}

        .main .block-container {{
            padding-top: 2rem;
            max-width: 900px;
        }}

        .game-title {{
            font-size: {title_font}px !important;
            font-weight: 800 !important;
            color: {colors["primary"]} !important;
            text-align: center;
            margin-bottom: 0.5rem;
        }}

        .game-subtitle {{
            font-size: {subtitle_font}px !important;
            color: {colors["text"]} !important;
            text-align: center;
            margin-bottom: 1.5rem;
        }}

        .info-card {{
            background-color: {colors["card_bg"]};
            border: {border_width} solid {colors["primary"]};
            border-radius: 16px;
            padding: 1.2rem 1.5rem;
            margin: 1rem 0;
            font-size: {base_font}px !important;
            color: {colors["text"]} !important;
        }}

        .stats-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            justify-content: center;
            margin: 1rem 0;
        }}

        .stat-item {{
            background-color: {colors["card_bg"]};
            border: {border_width} solid {colors["secondary"]};
            border-radius: 12px;
            padding: 0.8rem 1.2rem;
            font-size: {base_font}px !important;
            font-weight: 700;
            color: {colors["text"]} !important;
            min-width: 140px;
            text-align: center;
        }}

        .question-box {{
            background-color: {colors["card_bg"]};
            border: {border_width} solid {colors["accent"]};
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1.5rem 0;
            font-size: {subtitle_font}px !important;
            font-weight: 700;
            color: {colors["text"]} !important;
            text-align: center;
        }}

        .feedback-correct {{
            background-color: {colors["correct_bg"]};
            border: {border_width} solid {colors["correct_border"]};
            border-radius: 12px;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            color: #FFFFFF !important;
            font-size: {base_font}px !important;
            font-weight: 700;
            animation: fadeIn 0.4s ease-in;
        }}

        .feedback-wrong {{
            background-color: {colors["wrong_bg"]};
            border: {border_width} solid {colors["wrong_border"]};
            border-radius: 12px;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            color: #000000 !important;
            font-size: {base_font}px !important;
            font-weight: 700;
            animation: fadeIn 0.4s ease-in;
        }}

        .feedback-icon {{
            font-size: {subtitle_font}px !important;
            margin-right: 0.5rem;
        }}

        .result-card {{
            background-color: {colors["card_bg"]};
            border: {border_width} solid {colors["accent"]};
            border-radius: 20px;
            padding: 2rem;
            margin: 1.5rem 0;
            text-align: center;
            font-size: {base_font}px !important;
            color: {colors["text"]} !important;
        }}

        .result-title {{
            font-size: {title_font}px !important;
            font-weight: 800;
            color: {colors["primary"]} !important;
            margin-bottom: 1rem;
        }}

        .accessibility-panel {{
            background-color: {colors["card_bg"]};
            border: {border_width} solid {colors["secondary"]};
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
        }}

        .accessibility-panel h3 {{
            font-size: {subtitle_font}px !important;
            color: {colors["primary"]} !important;
        }}

        .welcome-card {{
            background: linear-gradient(135deg, {colors["card_bg"]} 0%, {colors["secondary"]}22 100%);
            border: {border_width} solid {colors["primary"]};
            border-radius: 20px;
            padding: 2rem;
            margin: 1rem 0;
            text-align: center;
        }}

        .welcome-card p {{
            font-size: {base_font}px !important;
            color: {colors["text"]} !important;
            line-height: 1.6;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(-8px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        /* Botões Streamlit personalizados */
        div[data-testid="stButton"] > button {{
            font-size: {button_font}px !important;
            font-weight: 700 !important;
            padding: 0.85rem 1.5rem !important;
            border-radius: 12px !important;
            border: {border_width} solid {button_border} !important;
            min-height: 3.2rem !important;
            width: 100% !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease !important;
        }}

        div[data-testid="stButton"] > button:hover {{
            transform: scale(1.02);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }}

        div[data-testid="stButton"] > button:active {{
            transform: scale(0.98);
        }}

        /* Botões de alternativa */
        .alt-button div[data-testid="stButton"] > button {{
            background-color: {colors["button_bg"]} !important;
            color: {"#FFFFFF" if high_contrast else "#000000"} !important;
            text-align: left !important;
            padding: 1rem 1.5rem !important;
            min-height: 3.8rem !important;
            margin-bottom: 0.5rem !important;
        }}

        .alt-button div[data-testid="stButton"] > button:hover {{
            background-color: {colors["button_hover"]} !important;
            color: #FFFFFF !important;
        }}

        .alt-button-selected div[data-testid="stButton"] > button {{
            outline: 4px solid {colors["accent"]} !important;
            outline-offset: 2px;
            font-weight: 800 !important;
        }}

        /* Labels e inputs */
        label, .stMarkdown, p, span, h1, h2, h3, h4 {{
            font-size: inherit !important;
        }}

        .stRadio > label, .stSelectbox > label, .stTextInput > label {{
            font-size: {base_font}px !important;
            font-weight: 600 !important;
        }}

        input[type="text"] {{
            font-size: {base_font}px !important;
        }}

        .stAlert {{
            font-size: {base_font}px !important;
        }}

        /* Responsividade */
        @media (max-width: 768px) {{
            .game-title {{
                font-size: {base_font + 8}px !important;
            }}
            .stats-row {{
                flex-direction: column;
                align-items: stretch;
            }}
            .stat-item {{
                min-width: unset;
            }}
        }}

        /* Modo alto contraste - fundo geral */
        {"." if not high_contrast else ""}
        {f'''
        .stApp {{
            background-color: {colors["background"]} !important;
            color: {colors["text"]} !important;
        }}
        .stMarkdown, .stText, p, span, label, h1, h2, h3 {{
            color: {colors["text"]} !important;
        }}
        ''' if high_contrast else ''}
    </style>
    """
