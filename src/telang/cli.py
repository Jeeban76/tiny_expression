from .lexer import Lexer
from .parser import Parser
from .interpreter import Interpreter

def run(text):
    lexer = Lexer(text)
    parser = Parser(lexer)
    tree = parser.expr()
    interpreter = Interpreter()
    return interpreter.visit(tree)

def repl():
    print("TELang REPL (type 'exit' to quit)")
    while True:
        try:
            text = input(">> ")
            if text == "exit":
                break
            print(run(text))
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    repl()
