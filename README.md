# Options Pricing Model

A Python project for pricing financial options using Black-Scholes and Binomial Tree models.

## Structure

- `src/`: Source code for pricing models and CLI
- `tests/`: Unit tests
- `requirements.txt`: Project dependencies

## Usage

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the CLI:
   ```
   python -m src.cli --model black_scholes --S 100 --K 100 --T 1 --r 0.05 --sigma 0.2 --option_type call
   python -m src.cli --model binomial --S 100 --K 100 --T 1 --r 0.05 --sigma 0.2 --option_type put --N 100 --american
   ```

3. Run tests:
   ```
   pytest
   ```

## Features

- Black-Scholes model for European options
- Binomial Tree model for American options
- Extensible for Greeks and implied volatility calculations
