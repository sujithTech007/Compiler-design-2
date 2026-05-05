# Token Density Analyzer (Compiler Design)

This repository contains a Python script (`token_density.py`) used for analyzing the token density of source code files based on their extracted tokens. It helps in assessing code complexity by calculating the average number of tokens per line.

## Features
- **Token Counting**: Calculates the total number of tokens for each file.
- **Line Counting**: Determines the number of unique lines in each file.
- **Token Density Calculation**: Computes the ratio of tokens to lines (Tokens / Lines).
- **Complexity Classification**:
  - `High`: Density > 3
  - `Medium`: Density between 2 and 3
  - `Low`: Density ≤ 2
- **Token Heavy Flag**: Flags files as "Token Heavy" if their density exceeds a defined threshold.
- **CSV Export**: Automatically saves the analyzed results into an `output.csv` file for easy reporting.

## Prerequisites
- Python 3.x
- Pandas library (`pip install pandas`)

## Usage
1. Ensure your input data is stored in a file named `tokens.csv` in the same directory. The CSV should contain at least two columns: `File`, `Token`, and `Line_Number`.
2. Run the analyzer script:

```bash
python token_density.py
