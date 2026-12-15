# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0

"""Step 1: read a first-order logic formula typed as plain text.

Typing conventions (ASCII only, so you never need special symbols):
    all x (...)      means  "for all x"
    exists x (...)   means  "there exists x"
    ~                means  "not"
    &                means  "and"
    |                means  "or"
    ->               means  "implies"
    <->              means  "if and only if"
    Student(x)       is a predicate (a yes/no property of x)

A formula is turned into a small tree made of tuples, for example:
    "all x (P(x) -> Q(x))"
becomes
    ("all", "x", ("imp", ("pred", "P", ("x",)), ("pred", "Q", ("x",))))
"""

import re


class FormulaError(ValueError):
    # Raised when a formula cannot be read. The message says what is wrong.
    pass


# One token is: an arrow, a single symbol, or a word (letters, digits, underscore).
TOKEN_PATTERN = re.compile(r"\s*(<->|->|[~&|(),]|[A-Za-z_][A-Za-z0-9_]*)")

# Words that have a special meaning and cannot be used as predicate names.
QUANTIFIER_WORDS = ("all", "exists")


def tokenize(text):
    # Cut the text into a list of tokens, for example ['all', 'x', '(', ...].
    text = text.strip()
    tokens = []
    position = 0
    while position < len(text):
        match = TOKEN_PATTERN.match(text, position)
        if match is None:
            raise FormulaError(
                f"Unexpected character {text[position]!r} at position {position} in: {text}"
            )
        tokens.append(match.group(1))
        position = match.end()
    return tokens


class _Parser:
    # Reads a token list from left to right and builds the tree.

    def __init__(self, tokens, original_text):
        self.tokens = tokens
        self.position = 0
        self.original_text = original_text

    # --- small helpers -------------------------------------------------
    def peek(self):
        # Look at the next token without using it up.
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

    def take(self):
        # Use up and return the next token.
        token = self.peek()
        if token is None:
            raise FormulaError(f"The formula ends too early: {self.original_text}")
        self.position += 1
        return token

    def expect(self, wanted):
        # Use up the next token, which must be exactly `wanted`.
        token = self.take()
        if token != wanted:
            raise FormulaError(
                f"Expected {wanted!r} but found {token!r} in: {self.original_text}"
            )

    def take_name(self):
        # Use up the next token, which must be a plain name such as x or Student.
        token = self.take()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token) or token in QUANTIFIER_WORDS:
            raise FormulaError(f"Expected a name but found {token!r} in: {self.original_text}")
        return token

    # --- one method per precedence level (weakest binding first) --------
    def parse_iff(self):
        left = self.parse_imp()
        while self.peek() == "<->":
            self.take()
            left = ("iff", left, self.parse_imp())
        return left

    def parse_imp(self):
        left = self.parse_or()
        if self.peek() == "->":
            self.take()
            # "A -> B -> C" is read as "A -> (B -> C)", the usual convention.
            return ("imp", left, self.parse_imp())
        return left

    def parse_or(self):
        left = self.parse_and()
        while self.peek() == "|":
            self.take()
            left = ("or", left, self.parse_and())
        return left

    def parse_and(self):
        left = self.parse_unary()
        while self.peek() == "&":
            self.take()
            left = ("and", left, self.parse_unary())
        return left

    def parse_unary(self):
        token = self.peek()
        if token == "~":
            self.take()
            return ("not", self.parse_unary())
        if token in QUANTIFIER_WORDS:
            self.take()
            variable = self.take_name()
            # The quantifier covers only the next unit, so always bracket the body.
            return (token, variable, self.parse_unary())
        if token == "(":
            self.take()
            inner = self.parse_iff()
            self.expect(")")
            return inner
        return self.parse_predicate()

    def parse_predicate(self):
        name = self.take_name()
        self.expect("(")
        arguments = [self.take_name()]
        while self.peek() == ",":
            self.take()
            arguments.append(self.take_name())
        self.expect(")")
        return ("pred", name, tuple(arguments))


def parse(text):
    # Turn formula text into a tree. Raises FormulaError with a friendly message.
    tokens = tokenize(text)
    if not tokens:
        raise FormulaError("The formula is empty.")
    parser = _Parser(tokens, text)
    tree = parser.parse_iff()
    if parser.peek() is not None:
        raise FormulaError(
            f"Unexpected {parser.peek()!r} after the end of the formula: {text}"
        )
    free = free_variables(tree)
    if free:
        raise FormulaError(
            f"Variable(s) {sorted(free)} are not bound by all/exists in: {text}"
        )
    predicate_arities(tree)  # raises if one name is used with two different arities
    return tree


def free_variables(tree, bound=frozenset()):
    # Return the set of variables used but not introduced by all/exists.
    kind = tree[0]
    if kind == "pred":
        return {name for name in tree[2] if name not in bound}
    if kind == "not":
        return free_variables(tree[1], bound)
    if kind in ("all", "exists"):
        return free_variables(tree[2], bound | {tree[1]})
    return free_variables(tree[1], bound) | free_variables(tree[2], bound)


def predicate_arities(tree, found=None):
    # Return {predicate name: number of arguments}, checking it never changes.
    if found is None:
        found = {}
    kind = tree[0]
    if kind == "pred":
        name, count = tree[1], len(tree[2])
        if found.setdefault(name, count) != count:
            raise FormulaError(f"Predicate {name} is used with different numbers of arguments.")
    elif kind == "not":
        predicate_arities(tree[1], found)
    elif kind in ("all", "exists"):
        predicate_arities(tree[2], found)
    else:
        predicate_arities(tree[1], found)
        predicate_arities(tree[2], found)
    return found