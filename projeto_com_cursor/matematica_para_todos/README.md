# Matemática para Todos

Jogo educativo de matemática inclusivo, desenvolvido com Python e Streamlit, pensado especialmente para pessoas com daltonismo.

## Objetivo

Criar uma experiência de aprendizado divertida e acessível, onde **nenhuma informação essencial depende exclusivamente de cores**. Feedback visual, textual e sonoro trabalham juntos para garantir que todos possam jogar e aprender.

## Público-alvo

- Estudantes que desejam praticar matemática de forma lúdica
- Pessoas com daltonismo (protanopia, deuteranopia, tritanopia)
- Usuários que precisam de fontes maiores ou alto contraste
- Qualquer pessoa que queira um jogo educativo acessível

## Funcionalidades

- **3 níveis de dificuldade:** Fácil, Médio e Difícil
- **10 questões por partida** com alternativas embaralhadas (A, B, C, D)
- **Sistema de pontuação:** 10 / 20 / 30 pontos por acerto
- **Feedback acessível:** símbolos ✓/✗ + texto + cor
- **Tela de resultados** com aproveitamento e classificação textual
- **Reinício do jogo** a qualquer momento após o fim da partida

## Recursos de acessibilidade

| Recurso | Descrição |
|---------|-----------|
| **Paleta acessível** | Cores com boa distinção (azul, laranja, amarelo) — sem depender de verde × vermelho |
| **Símbolos + texto** | ✓ Resposta correta / ✗ Resposta incorreta em todas as mensagens |
| **Modo alto contraste** | Fundo escuro, texto claro, bordas destacadas |
| **Tamanho da fonte** | Normal (18px), Grande (24px), Muito grande (30px) |
| **Controle de som** | Ativar/desativar efeitos sonoros |
| **Botões grandes** | Fáceis de clicar ou tocar em telas menores |

## Tecnologias

- Python 3
- Streamlit
- HTML/CSS (personalização visual)
- JavaScript (Web Audio API como fallback de som)
- NumPy (geração de áudio)

## Instalação

```bash
cd matematica_para_todos
pip install -r requirements.txt
```

### Gerar arquivos de áudio (opcional)

Os sons funcionam mesmo sem arquivos (via Web Audio API). Para criar os arquivos em `assets/`:

```bash
python scripts/generate_audio.py
```

## Execução

```bash
streamlit run app.py
```

A aplicação abrirá no navegador (geralmente em `http://localhost:8501`).

## Estrutura das pastas

```
matematica_para_todos/
│
├── app.py                  # Interface e fluxo do jogo
├── requirements.txt        # Dependências Python
├── README.md
│
├── assets/                 # Arquivos de áudio
│   ├── click.mp3
│   ├── correct.mp3
│   ├── wrong.mp3
│   └── victory.mp3
│
├── scripts/
│   └── generate_audio.py   # Gera os sons
│
└── utils/
    ├── questions.py        # Geração e validação de questões
    ├── accessibility.py    # CSS, fontes, cores, alto contraste
    └── audio.py            # Reprodução de sons
```

## Como adicionar novos sons

1. Coloque o arquivo `.mp3` ou `.wav` na pasta `assets/`.
2. Registre o nome em `SOUND_FILES` em `utils/audio.py`:

```python
SOUND_FILES = {
    "click": "click.mp3",
    "novo_som": "novo_som.mp3",  # adicionar aqui
}
```

3. Crie uma função auxiliar em `audio.py`:

```python
def play_novo_som(sound_enabled: bool) -> None:
    play_sound("novo_som", sound_enabled)
```

4. Chame a função no momento desejado em `app.py`.

## Como adicionar novos níveis de dificuldade

1. Abra `utils/questions.py` e adicione uma entrada em `DIFFICULTY_CONFIG`:

```python
"Expert": {
    "operations": ["addition", "subtraction", "multiplication", "division", "combined"],
    "points": 50,
    "number_range": (10, 200),
},
```

2. Inclua o novo nível na lista de opções em `app.py`:

```python
options=["Fácil", "Médio", "Difícil", "Expert"]
```

## Testes realizados

- Geração correta de adições, subtrações, multiplicações, divisões e operações combinadas
- Divisões sempre com resultado inteiro (sem decimais)
- Sem divisão por zero
- Alternativas sem duplicatas e com apenas uma resposta correta
- Interface compreensível com símbolos ✓/✗ independente de cores
- Fonte grande e alto contraste aplicados globalmente
- Estado preservado entre reruns do Streamlit

## Licença

Projeto educacional — livre para uso e modificação.
