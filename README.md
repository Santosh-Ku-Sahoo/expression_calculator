# Expression Calculator

A compiler-designed mathematical expression evaluator that supports basic arithmetic operations, exponentiation, and parentheses. The project uses fundamental compiler components including a lexer, parser, and evaluator to process and calculate mathematical expressions.

## Features

*   **Supported Operations:** Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`), Exponentiation (`^`).
*   **Parentheses:** Supports `()` for overriding operator precedence.
*   **Interfaces:** Includes both a Command Line Interface (CLI) and a Streamlit-based Web Interface.
*   **Compiler Design:** Structured using separate Lexer, Parser, and Evaluator modules.

## Project Structure

*   `app.py`: Streamlit web application.
*   `calc.py`: Command Line Interface (CLI) loop.
*   `lexer.py`: Lexical analyzer that breaks input string into tokens.
*   `parser_module.py`: Syntax analyzer that builds an Abstract Syntax Tree (AST) from tokens.
*   `evaluator.py`: Walks the AST to calculate the final result.
*   `ast_nodes.py`: Defines the structures for the Abstract Syntax Tree.
*   `test_calc.py`: Test suite for the calculator components.

## Getting Started

### Prerequisites

You need Python installed on your system.
For the web interface, you'll need the `streamlit` package.

### Installation

If you intend to use the web interface, install the required dependencies:

```bash
pip install streamlit
```

### Usage

**Command Line Interface (CLI):**

Run `calc.py` to start the interactive REPL.

```bash
python calc.py
```
Example:
```text
calc> 2 + 3 * (4 - 1)
11.0
calc> exit
```

**Web Interface:**

Run the Streamlit application using `app.py`.

```bash
streamlit run app.py
```
This will open the calculator interface in your default web browser.
