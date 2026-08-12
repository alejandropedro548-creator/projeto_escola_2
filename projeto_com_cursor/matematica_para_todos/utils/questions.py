"""
Geração e validação de questões matemáticas.
"""

import random
from dataclasses import dataclass
from typing import List, Optional, Tuple


DIFFICULTY_CONFIG = {
    "Fácil": {
        "operations": ["addition", "subtraction"],
        "points": 10,
        "number_range": (1, 20),
    },
    "Médio": {
        "operations": ["addition", "subtraction", "multiplication", "division"],
        "points": 20,
        "number_range": (2, 50),
    },
    "Difícil": {
        "operations": ["addition", "subtraction", "multiplication", "division", "combined"],
        "points": 30,
        "number_range": (5, 100),
    },
}

OPERATION_SYMBOLS = {
    "addition": "+",
    "subtraction": "-",
    "multiplication": "×",
    "division": "÷",
}


@dataclass
class Question:
    """Representa uma questão matemática com alternativas."""

    enunciado: str
    alternatives: List[Tuple[str, int]]  # (label ex: "A) 56", value)
    correct_answer: int
    correct_label: str
    operation_type: str


def _generate_addition(min_val: int, max_val: int) -> Tuple[str, int]:
    a = random.randint(min_val, max_val)
    b = random.randint(min_val, max_val)
    return f"Quanto é {a} + {b}?", a + b


def _generate_subtraction(min_val: int, max_val: int) -> Tuple[str, int]:
    a = random.randint(min_val, max_val)
    b = random.randint(min_val, a)  # garante resultado não negativo
    return f"Quanto é {a} - {b}?", a - b


def _generate_multiplication(min_val: int, max_val: int) -> Tuple[str, int]:
    a = random.randint(min_val, min(max_val // 2, 12))
    b = random.randint(min_val, min(max_val // 2, 12))
    return f"Quanto é {a} × {b}?", a * b


def _generate_division(min_val: int, max_val: int) -> Tuple[str, int]:
    """Gera divisão com resultado inteiro (sem decimais)."""
    divisor = random.randint(2, 12)
    quotient = random.randint(min_val, max(max_val // divisor, min_val))
    dividend = divisor * quotient
    if dividend == 0:
        dividend = divisor * random.randint(1, 10)
        quotient = dividend // divisor
    return f"Quanto é {dividend} ÷ {divisor}?", quotient


def _generate_combined(min_val: int, max_val: int) -> Tuple[str, int]:
    """Operações combinadas simples: (a + b) × c ou a × b + c."""
    pattern = random.choice(["add_mul", "mul_add", "sub_mul"])

    if pattern == "add_mul":
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        c = random.randint(2, 5)
        result = (a + b) * c
        enunciado = f"Quanto é ({a} + {b}) × {c}?"
    elif pattern == "mul_add":
        a = random.randint(2, 8)
        b = random.randint(2, 8)
        c = random.randint(1, 20)
        result = a * b + c
        enunciado = f"Quanto é {a} × {b} + {c}?"
    else:
        a = random.randint(10, 30)
        b = random.randint(1, 9)
        c = random.randint(2, 4)
        result = (a - b) * c
        enunciado = f"Quanto é ({a} - {b}) × {c}?"

    return enunciado, result


GENERATORS = {
    "addition": _generate_addition,
    "subtraction": _generate_subtraction,
    "multiplication": _generate_multiplication,
    "division": _generate_division,
    "combined": _generate_combined,
}


def _generate_wrong_answers(correct: int, count: int = 3) -> List[int]:
    """Gera alternativas incorretas distintas da resposta correta."""
    wrong = set()
    attempts = 0
    max_attempts = 100

    offsets = [-3, -2, -1, 1, 2, 3, 5, 7, 10, -5, -7, -10, 4, -4, 6, -6]

    while len(wrong) < count and attempts < max_attempts:
        attempts += 1
        if random.random() < 0.5 and correct != 0:
            candidate = correct + random.choice(offsets)
        else:
            candidate = correct + random.randint(-15, 15)

        if candidate != correct and candidate >= 0 and candidate not in wrong:
            wrong.add(candidate)

    while len(wrong) < count:
        candidate = random.randint(max(0, correct - 20), correct + 20)
        if candidate != correct and candidate not in wrong:
            wrong.add(candidate)

    return list(wrong)[:count]


def validate_question(question: Question) -> bool:
    """Valida se a questão está correta e possui apenas uma resposta certa."""
    if not question.enunciado or not question.alternatives:
        return False

    if len(question.alternatives) != 4:
        return False

    values = [alt[1] for alt in question.alternatives]
    if len(set(values)) != 4:
        return False

    correct_count = sum(1 for v in values if v == question.correct_answer)
    if correct_count != 1:
        return False

    labels = [alt[0] for alt in question.alternatives]
    if len(set(labels)) != 4:
        return False

    return True


def generate_question(difficulty: str, max_retries: int = 20) -> Optional[Question]:
    """
    Gera uma questão matemática aleatória para o nível de dificuldade informado.
    Retorna None se não conseguir gerar após várias tentativas.
    """
    if difficulty not in DIFFICULTY_CONFIG:
        return None

    config = DIFFICULTY_CONFIG[difficulty]
    min_val, max_val = config["number_range"]
    operations = config["operations"]

    for _ in range(max_retries):
        operation = random.choice(operations)
        generator = GENERATORS.get(operation)
        if not generator:
            continue

        try:
            enunciado, correct_answer = generator(min_val, max_val)
        except (ValueError, ZeroDivisionError):
            continue

        if correct_answer < 0:
            continue

        wrong_answers = _generate_wrong_answers(correct_answer, 3)
        all_answers = [correct_answer] + wrong_answers
        random.shuffle(all_answers)

        labels = ["A", "B", "C", "D"]
        alternatives = []
        correct_label = ""

        for i, answer in enumerate(all_answers):
            label = f"{labels[i]}) {answer}"
            alternatives.append((label, answer))
            if answer == correct_answer:
                correct_label = labels[i]

        question = Question(
            enunciado=enunciado,
            alternatives=alternatives,
            correct_answer=correct_answer,
            correct_label=correct_label,
            operation_type=operation,
        )

        if validate_question(question):
            return question

    return None


def generate_questions(difficulty: str, count: int = 10) -> List[Question]:
    """Gera uma lista de questões para uma partida."""
    questions = []
    attempts = 0
    max_attempts = count * 30

    while len(questions) < count and attempts < max_attempts:
        attempts += 1
        question = generate_question(difficulty)
        if question is not None:
            questions.append(question)

    return questions


def get_points_for_difficulty(difficulty: str) -> int:
    """Retorna a pontuação por acerto para a dificuldade."""
    config = DIFFICULTY_CONFIG.get(difficulty)
    return config["points"] if config else 10


def get_performance_message(percentage: float) -> str:
    """Retorna mensagem textual baseada no aproveitamento."""
    if percentage >= 90:
        return "Excelente! Você foi muito bem!"
    if percentage >= 70:
        return "Muito bom! Continue praticando!"
    if percentage >= 50:
        return "Bom trabalho! Você pode melhorar ainda mais."
    return "Continue praticando. Você vai conseguir!"
