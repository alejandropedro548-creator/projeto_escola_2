# Matemática para Todos

O **Matemática para Todos** é um jogo educativo de matemática feito com carinho para apoiar a aprendizagem de estudantes daltônicos e de estudantes com dificuldade na visão. O projeto foi desenvolvido para ser utilizado pela escola nas aulas de **AE**, com uma interface simples, acolhedora e pensada para que mais estudantes consigam participar das atividades de matemática.

## Proposta de inclusão

A ideia do projeto é tornar o treino de matemática mais acessível: em vez de depender apenas de cores ou de textos pequenos, o jogo combina símbolos, contraste, fontes grandes e sons para comunicar as informações de mais de uma forma. Assim, cada estudante pode jogar no seu ritmo, com mais autonomia e confiança.

## Funcionalidades

- Perguntas de matemática geradas para o treino dos estudantes;
- Níveis de dificuldade, para avançar aos poucos;
- Pontuação durante o jogo, para acompanhar o progresso;
- Módulos organizados de perguntas, acessibilidade e áudio.

## Recursos de acessibilidade

- **Símbolos além de cor:** as respostas usam símbolos como ✓, ✗, ★ e ●, para que a informação não dependa só da cor;
- **Alto contraste:** temas visuais com contraste forte para facilitar a leitura;
- **Fontes grandes:** textos maiores e mais legíveis;
- **Som:** efeitos sonoros de acerto e erro, gerados com JavaScript/Web Audio, como apoio além do visual.

## Tecnologias utilizadas

- **Python**
- **Streamlit** — interface web do jogo
- **HTML/CSS** — personalização visual e dos temas de acessibilidade
- **JavaScript/Web Audio** — efeitos sonoros no navegador
- **NumPy** — apoio à geração dos dados do jogo

## Como rodar

O código do jogo fica na pasta `projeto_com_cursor/matematica_para_todos`. Clone o repositório, entre nessa pasta, instale as dependências e execute o arquivo principal:

```bash
cd projeto_com_cursor/matematica_para_todos
pip install -r requirements.txt
streamlit run app.py
```

Depois, abra no navegador o endereço local indicado pelo Streamlit no terminal.

## Estrutura do projeto

```text
projeto_com_cursor/
└── matematica_para_todos/
    ├── app.py              # arquivo principal do jogo
    ├── requirements.txt    # dependências do projeto
    └── utils/
        ├── acessibilidade.py  # temas e recursos de acessibilidade
        ├── audio.py           # efeitos sonoros
        └── perguntas.py       # geração das perguntas de matemática
```

## Observação

Este é um projeto educacional em evolução, feito para uso em sala de aula. Sugestões de melhoria, especialmente de acessibilidade, são muito bem-vindas.
