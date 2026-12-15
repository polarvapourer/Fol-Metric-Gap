# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0

"""Step 4: the 10 invented English statements with their formulas.

Each entry is (English sentence, reference formula, [candidate formulas]).
The reference is the formula you believe is right. The candidates look similar
to it. Some are wrong, and a few are correct rewrites. The program decides
which is which by brute force, so you do not label them by hand.
"""

STATEMENTS = [
    (
        "Every student is enrolled.",
        "all x (Student(x) -> Enrolled(x))",
        [
            "all x (~Student(x) | Enrolled(x))",
            "exists x (Student(x) -> Enrolled(x))",
            "all x (Student(x) & Enrolled(x))",
            "all x (Enrolled(x) -> Student(x))",
        ],
    ),
    (
        "Some cat is black.",
        "exists x (Cat(x) & Black(x))",
        [
            "exists x (Cat(x) -> Black(x))",
            "all x (Cat(x) & Black(x))",
            "exists x (Cat(x) | Black(x))",
        ],
    ),
    (
        "No bird is a mammal.",
        "all x (Bird(x) -> ~Mammal(x))",
        [
            "~exists x (Bird(x) & Mammal(x))",
            "all x (Bird(x) -> Mammal(x))",
            "exists x (Bird(x) -> ~Mammal(x))",
            "all x (~Bird(x) -> ~Mammal(x))",
        ],
    ),
    (
        "Not every dog barks.",
        "~all x (Dog(x) -> Barks(x))",
        [
            "exists x (Dog(x) & ~Barks(x))",
            "all x (Dog(x) -> ~Barks(x))",
            "exists x (Dog(x) -> ~Barks(x))",
            "~exists x (Dog(x) & Barks(x))",
        ],
    ),
    (
        "Everyone who studies passes or retakes.",
        "all x (Studies(x) -> (Passes(x) | Retakes(x)))",
        [
            "all x ((Studies(x) -> Passes(x)) | Retakes(x))",
            "all x ((Studies(x) | Passes(x)) -> Retakes(x))",
            "all x (Studies(x) -> (Passes(x) & Retakes(x)))",
            "exists x (Studies(x) -> (Passes(x) | Retakes(x)))",
        ],
    ),
    (
        "Everyone loves someone.",
        "all x (exists y Loves(x, y))",
        [
            "exists y (all x Loves(x, y))",
            "all x (all y Loves(x, y))",
            "exists x (exists y Loves(x, y))",
        ],
    ),
    (
        "Only students get discounts.",
        "all x (Discount(x) -> Student(x))",
        [
            "all x (~Student(x) -> ~Discount(x))",
            "all x (Student(x) -> Discount(x))",
            "exists x (Discount(x) -> Student(x))",
            "all x (Discount(x) & Student(x))",
        ],
    ),
    (
        "Someone is both a singer and a dancer.",
        "exists x (Singer(x) & Dancer(x))",
        [
            "(exists x Singer(x)) & (exists x Dancer(x))",
            "exists x (Singer(x) | Dancer(x))",
            "all x (Singer(x) & Dancer(x))",
        ],
    ),
    (
        "Every number is even or odd, but not both.",
        "all x (Even(x) <-> ~Odd(x))",
        [
            "all x (Even(x) | Odd(x))",
            "all x (Even(x) -> ~Odd(x))",
            "exists x (Even(x) <-> ~Odd(x))",
        ],
    ),
    (
        "If everyone is asleep, then someone is dreaming.",
        "(all x Asleep(x)) -> (exists x Dreams(x))",
        [
            "all x (Asleep(x) -> (exists y Dreams(y)))",
            "all x (Asleep(x) -> Dreams(x))",
            "exists x (Asleep(x) -> Dreams(x))",
            "(exists x Asleep(x)) -> (all x Dreams(x))",
        ],
    ),
]