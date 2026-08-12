"""
Matemática para Todos - Jogo educativo inclusivo.
Aplicação principal Streamlit.
"""

import streamlit as st

from utils.accessibility import get_accessibility_css
from utils.audio import (
    play_click_sound,
    play_correct_sound,
    play_victory_sound,
    play_wrong_sound,
)
from utils.questions import (
    generate_questions,
    get_performance_message,
    get_points_for_difficulty,
)

# --- Configuração da página ---
st.set_page_config(
    page_title="Matemática para Todos",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded",
)

TOTAL_QUESTIONS = 10


def init_session_state():
    """Inicializa variáveis de estado da sessão."""
    defaults = {
        "score": 0,
        "correct_answers": 0,
        "wrong_answers": 0,
        "current_question": 0,
        "total_questions": TOTAL_QUESTIONS,
        "player_name": "",
        "difficulty": None,
        "font_size": "Normal",
        "high_contrast": False,
        "sound_enabled": True,
        "game_started": False,
        "game_finished": False,
        "questions": [],
        "last_feedback": None,
        "last_feedback_type": None,
        "show_accessibility": False,
        "answered_current": False,
        "pending_sound": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def apply_styles():
    """Aplica CSS de acessibilidade."""
    css = get_accessibility_css(
        st.session_state.font_size,
        st.session_state.high_contrast,
    )
    st.markdown(css, unsafe_allow_html=True)


def play_pending_sound():
    """Reproduz som pendente após rerun."""
    sound = st.session_state.get("pending_sound")
    if sound:
        sound_enabled = st.session_state.sound_enabled
        if sound == "click":
            play_click_sound(sound_enabled)
        elif sound == "correct":
            play_correct_sound(sound_enabled)
        elif sound == "wrong":
            play_wrong_sound(sound_enabled)
        elif sound == "victory":
            play_victory_sound(sound_enabled)
        st.session_state.pending_sound = None


def reset_game():
    """Reinicia o jogo mantendo configurações de acessibilidade."""
    st.session_state.score = 0
    st.session_state.correct_answers = 0
    st.session_state.wrong_answers = 0
    st.session_state.current_question = 0
    st.session_state.game_started = False
    st.session_state.game_finished = False
    st.session_state.questions = []
    st.session_state.last_feedback = None
    st.session_state.last_feedback_type = None
    st.session_state.answered_current = False


def start_game():
    """Inicia uma nova partida."""
    difficulty = st.session_state.difficulty
    questions = generate_questions(difficulty, TOTAL_QUESTIONS)

    if len(questions) < TOTAL_QUESTIONS:
        st.error(
            "Não foi possível gerar todas as questões. "
            "Por favor, tente novamente."
        )
        return False

    st.session_state.questions = questions
    st.session_state.score = 0
    st.session_state.correct_answers = 0
    st.session_state.wrong_answers = 0
    st.session_state.current_question = 0
    st.session_state.game_started = True
    st.session_state.game_finished = False
    st.session_state.last_feedback = None
    st.session_state.last_feedback_type = None
    st.session_state.answered_current = False
    return True


def render_accessibility_sidebar():
    """Renderiza painel de acessibilidade na barra lateral."""
    st.sidebar.markdown("### ♿ Acessibilidade")

    font_size = st.sidebar.selectbox(
        "Tamanho da fonte",
        options=["Normal", "Grande", "Muito grande"],
        index=["Normal", "Grande", "Muito grande"].index(
            st.session_state.font_size
        ),
        key="font_size_select",
    )
    st.session_state.font_size = font_size

    contrast_options = ["Desativado", "Ativado"]
    contrast_index = 1 if st.session_state.high_contrast else 0
    high_contrast = st.sidebar.selectbox(
        "Modo alto contraste",
        options=contrast_options,
        index=contrast_index,
        key="contrast_select",
    )
    st.session_state.high_contrast = high_contrast == "Ativado"

    sound_options = ["🔊 Som ativado", "🔇 Som desativado"]
    sound_index = 0 if st.session_state.sound_enabled else 1
    sound_choice = st.sidebar.selectbox(
        "Som",
        options=sound_options,
        index=sound_index,
        key="sound_select",
    )
    st.session_state.sound_enabled = sound_choice == "🔊 Som ativado"

    st.sidebar.markdown("---")
    st.sidebar.markdown(
        "**Dica:** Todas as informações usam texto e símbolos (✓/✗), "
        "nunca apenas cores."
    )


def render_home():
    """Renderiza a página inicial."""
    st.markdown(
        '<p class="game-title">🔢 Matemática para Todos</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="game-subtitle">Jogo educativo inclusivo de matemática</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="welcome-card">
            <p>
                Bem-vindo(a)! Este jogo foi criado para ser divertido e acessível
                para todos, Nosso aplicativo é um jogo matemático inclusivo que oferece recursos de acessibilidade para pessoas com baixa visão e daltonismo, além de feedback multimodal para ampliar a acessibilidade. Responda 10 questões
                matemáticas, acumule pontos e teste seus conhecimentos!
            </p>
            <p>
                ♿ Recursos de acessibilidade disponíveis na barra lateral:
                tamanho da fonte, alto contraste e controle de som.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        player_name = st.text_input(
            "Seu nome ou apelido",
            value=st.session_state.player_name,
            placeholder="Digite seu nome...",
            key="name_input",
        )
        st.session_state.player_name = player_name.strip()

    with col2:
        difficulty = st.selectbox(
            "Nível de dificuldade",
            options=["Fácil", "Médio", "Difícil"],
            index=(
                ["Fácil", "Médio", "Difícil"].index(st.session_state.difficulty)
                if st.session_state.difficulty
                else 0
            ),
            key="difficulty_select",
        )
        st.session_state.difficulty = difficulty

    st.markdown("<br>", unsafe_allow_html=True)

    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        if st.button("🎮 Começar jogo", use_container_width=True, type="primary"):
            st.session_state.pending_sound = "click"

            if not st.session_state.player_name:
                st.warning("Por favor, informe seu nome ou apelido para começar.")
            elif not st.session_state.difficulty:
                st.warning("Por favor, selecione um nível de dificuldade.")
            else:
                if start_game():
                    st.rerun()


def render_stats():
    """Renderiza estatísticas da partida."""
    q_num = st.session_state.current_question + 1
    total = st.session_state.total_questions

    st.markdown(
        f"""
        <div class="stats-row">
            <div class="stat-item">📋 Questão: {q_num}/{total}</div>
            <div class="stat-item">⭐ Pontuação: {st.session_state.score}</div>
            <div class="stat-item">✓ Acertos: {st.session_state.correct_answers}</div>
            <div class="stat-item">✗ Erros: {st.session_state.wrong_answers}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_feedback():
    """Renderiza feedback da última resposta."""
    if not st.session_state.last_feedback:
        return

    feedback_type = st.session_state.last_feedback_type
    feedback_text = st.session_state.last_feedback

    if feedback_type == "correct":
        st.markdown(
            f"""
            <div class="feedback-correct">
                <span class="feedback-icon">✓</span>
                {feedback_text}
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif feedback_type == "wrong":
        st.markdown(
            f"""
            <div class="feedback-wrong">
                <span class="feedback-icon">✗</span>
                {feedback_text}
            </div>
            """,
            unsafe_allow_html=True,
        )


def handle_answer(selected_value: int, selected_label: str):
    """Processa a resposta do jogador."""
    if st.session_state.answered_current:
        return

    current_idx = st.session_state.current_question
    question = st.session_state.questions[current_idx]
    points = get_points_for_difficulty(st.session_state.difficulty)

    st.session_state.pending_sound = "click"
    st.session_state.answered_current = True

    if selected_value == question.correct_answer:
        st.session_state.score += points
        st.session_state.correct_answers += 1
        st.session_state.last_feedback = (
            f"Resposta correta!<br>Você ganhou {points} pontos."
        )
        st.session_state.last_feedback_type = "correct"
        st.session_state.pending_sound = "correct"
    else:
        st.session_state.wrong_answers += 1
        st.session_state.last_feedback = (
            f"Resposta incorreta.<br>"
            f"A resposta correta é <strong>{question.correct_answer}</strong> "
            f"(alternativa {question.correct_label})."
        )
        st.session_state.last_feedback_type = "wrong"
        st.session_state.pending_sound = "wrong"


def next_question():
    """Avança para a próxima questão ou finaliza o jogo."""
    st.session_state.current_question += 1
    st.session_state.last_feedback = None
    st.session_state.last_feedback_type = None
    st.session_state.answered_current = False

    if st.session_state.current_question >= st.session_state.total_questions:
        st.session_state.game_finished = True
        percentage = (
            st.session_state.correct_answers / st.session_state.total_questions
        ) * 100
        if percentage >= 50:
            st.session_state.pending_sound = "victory"


def render_game():
    """Renderiza a tela do jogo em andamento."""
    player = st.session_state.player_name or "Jogador"
    difficulty = st.session_state.difficulty

    st.markdown(
        f'<p class="game-title">🔢 Matemática para Todos</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<p class="game-subtitle">Jogador: {player} | Dificuldade: {difficulty}</p>',
        unsafe_allow_html=True,
    )

    render_stats()
    render_feedback()

    current_idx = st.session_state.current_question
    question = st.session_state.questions[current_idx]

    st.markdown(
        f'<div class="question-box">❓ {question.enunciado}</div>',
        unsafe_allow_html=True,
    )

    if not st.session_state.answered_current:
        st.markdown("**Escolha uma alternativa:**")
        for label, value in question.alternatives:
            col = st.container()
            with col:
                st.markdown('<div class="alt-button">', unsafe_allow_html=True)
                if st.button(label, key=f"alt_{current_idx}_{label}", use_container_width=True):
                    handle_answer(value, label.split(")")[0])
                    st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
    else:
        col_next1, col_next2, col_next3 = st.columns([1, 2, 1])
        with col_next2:
            if st.button("➡️ Próxima questão", use_container_width=True, type="primary"):
                st.session_state.pending_sound = "click"
                next_question()
                st.rerun()


def render_results():
    """Renderiza a tela de resultados finais."""
    player = st.session_state.player_name or "Jogador"
    total = st.session_state.total_questions
    correct = st.session_state.correct_answers
    wrong = st.session_state.wrong_answers
    score = st.session_state.score
    percentage = (correct / total) * 100 if total > 0 else 0
    message = get_performance_message(percentage)

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-title">🏆 Fim de jogo!</div>
            <p style="font-size: inherit; font-weight: 700;">
                Parabéns, {player}!
            </p>
            <br>
            <p><strong>⭐ Pontuação:</strong> {score} pontos</p>
            <p><strong>✓ Acertos:</strong> {correct}</p>
            <p><strong>✗ Erros:</strong> {wrong}</p>
            <p><strong>📊 Aproveitamento:</strong> {percentage:.0f}%</p>
            <br>
            <p style="font-weight: 700; font-size: inherit;">{message}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Jogar novamente", use_container_width=True, type="primary"):
            st.session_state.pending_sound = "click"
            reset_game()
            st.rerun()


def main():
    init_session_state()
    apply_styles()
    render_accessibility_sidebar()
    play_pending_sound()

    if st.session_state.game_finished:
        render_results()
    elif st.session_state.game_started:
        render_game()
    else:
        render_home()


if __name__ == "__main__":
    main()
