"""
Testes de geração e validação de questões matemáticas.
Executar: python scripts/test_questions.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.questions import (
    DIFFICULTY_CONFIG,
    generate_question,
    generate_questions,
    validate_question,
    _generate_division,
)


def test_division_no_decimals():
    """Divisões devem ter resultado inteiro."""
    for _ in range(50):
        enunciado, result = _generate_division(2, 100)
        assert isinstance(result, int), f"Resultado decimal: {result}"
        assert result >= 0
        parts = enunciado.replace("Quanto é ", "").replace("?", "").split(" ÷ ")
        dividend = int(parts[0])
        divisor = int(parts[1])
        assert divisor != 0
        assert dividend % divisor == 0
    print("[OK] Divisoes com resultado inteiro")


def test_no_division_by_zero():
    """Nenhuma divisão por zero."""
    for _ in range(100):
        enunciado, result = _generate_division(2, 100)
        assert "÷ 0" not in enunciado
    print("[OK] Sem divisao por zero")


def test_unique_alternatives():
    """Alternativas devem ser únicas."""
    for difficulty in DIFFICULTY_CONFIG:
        questions = generate_questions(difficulty, 20)
        for q in questions:
            values = [alt[1] for alt in q.alternatives]
            assert len(set(values)) == 4, f"Alternativas duplicadas: {values}"
    print("[OK] Alternativas unicas")


def test_single_correct_answer():
    """Apenas uma alternativa correta."""
    for difficulty in DIFFICULTY_CONFIG:
        questions = generate_questions(difficulty, 20)
        for q in questions:
            correct_count = sum(
                1 for _, v in q.alternatives if v == q.correct_answer
            )
            assert correct_count == 1
            assert validate_question(q)
    print("[OK] Apenas uma resposta correta")


def test_all_difficulties_generate():
    """Todos os níveis geram 10 questões."""
    for difficulty in DIFFICULTY_CONFIG:
        questions = generate_questions(difficulty, 10)
        assert len(questions) == 10, f"{difficulty}: gerou {len(questions)} questões"
    print("[OK] Todos os niveis geram 10 questoes")


def test_combined_operations():
    """Nível difícil inclui operações combinadas."""
    types = set()
    for _ in range(30):
        q = generate_question("Difícil")
        if q:
            types.add(q.operation_type)
    assert "combined" in types
    print("[OK] Operacoes combinadas no nivel Dificil")


def test_math_correctness():
    """Verifica correção matemática das questões simples."""
    for _ in range(30):
        q = generate_question("Médio")
        if q is None:
            continue
        enunciado = q.enunciado
        if "+" in enunciado and "×" not in enunciado and "(" not in enunciado:
            parts = enunciado.replace("Quanto é ", "").replace("?", "").split(" + ")
            expected = int(parts[0]) + int(parts[1])
            assert q.correct_answer == expected
        elif "-" in enunciado and "×" not in enunciado and "(" not in enunciado:
            parts = enunciado.replace("Quanto é ", "").replace("?", "").split(" - ")
            expected = int(parts[0]) - int(parts[1])
            assert q.correct_answer == expected
    print("[OK] Calculos matematicos corretos")


if __name__ == "__main__":
    print("Executando testes de questões...\n")
    test_division_no_decimals()
    test_no_division_by_zero()
    test_unique_alternatives()
    test_single_correct_answer()
    test_all_difficulties_generate()
    test_combined_operations()
    test_math_correctness()
    print("\nTodos os testes passaram!")
