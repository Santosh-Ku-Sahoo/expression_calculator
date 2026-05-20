import sys
from lexer import Lexer, LexerError
from parser_module import Parser, ParserError
from evaluator import Evaluator, EvaluatorError

def main():
    print("Command Line Expression Calculator")
    print("Type 'exit' or 'quit' to terminate.")
    
    while True:
        try:
            text = input("calc> ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
            
        if not text.strip():
            continue
            
        if text.strip().lower() in ('exit', 'quit'):
            print("Exiting.")
            break
            
        try:
            lexer = Lexer(text)
            parser = Parser(lexer)
            tree = parser.parse()
            
            if tree is None:
                continue
                
            evaluator = Evaluator()
            result = evaluator.evaluate(tree)
            
            print(result)
            
        except (LexerError, ParserError, EvaluatorError) as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == '__main__':
    main()
