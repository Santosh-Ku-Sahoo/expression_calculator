import streamlit as st
from lexer import Lexer, LexerError
from parser_module import Parser, ParserError
from evaluator import Evaluator, EvaluatorError

st.set_page_config(page_title="Expression Calculator", page_icon="🧮")

st.title("🧮 Expression Calculator")
st.markdown("A compiler-designed mathematical expression evaluator.")
st.markdown("Supports basic arithmetic `+`, `-`, `*`, `/`, exponentiation `^`, and parentheses `()`.")

expression = st.text_input("Enter a mathematical expression:", "2 + 3 * (4 - 1)")

if st.button("Calculate"):
    if not expression.strip():
        st.warning("Please enter an expression.")
    else:
        try:
            lexer = Lexer(expression)
            parser = Parser(lexer)
            tree = parser.parse()
            
            if tree is not None:
                evaluator = Evaluator()
                result = evaluator.evaluate(tree)
                st.success(f"**Result:** {result}")
            else:
                st.info("Empty expression parsed.")
                
        except (LexerError, ParserError, EvaluatorError) as e:
            st.error(f"**Error:** {str(e)}")
        except Exception as e:
            st.error(f"**Unexpected Error:** {str(e)}")

st.markdown("---")
