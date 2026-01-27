from .token import *

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = text[self.pos] if text else None

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def integer(self):
        result = ""
        while self.current_char and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return int(result)

    def get_next_token(self):
        while self.current_char:

            if self.current_char.isspace():
                self.advance()
                continue

            if self.current_char.isdigit():
                return Token(INTEGER, self.integer())

            if self.current_char == '+':
                self.advance()
                return Token(PLUS)

            if self.current_char == '-':
                self.advance()
                return Token(MINUS)

            if self.current_char == '*':
                self.advance()
                return Token(MUL)

            if self.current_char == '/':
                self.advance()
                return Token(DIV)

            if self.current_char == '(':
                self.advance()
                return Token(LPAREN)

            if self.current_char == ')':
                self.advance()
                return Token(RPAREN)

            raise Exception(f"Invalid character: {self.current_char}")

        return Token(EOF)
