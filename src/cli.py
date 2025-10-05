import argparse
from black_scholes import black_scholes_price
from binomial_tree import binomial_tree_price

def main():
    parser = argparse.ArgumentParser(description="Options Pricing CLI")
    parser.add_argument('--model', choices=['black_scholes', 'binomial'], required=True, help='Pricing model to use')
    parser.add_argument('--S', type=float, required=True, help='Spot price')
    parser.add_argument('--K', type=float, required=True, help='Strike price')
    parser.add_argument('--T', type=float, required=True, help='Time to maturity (years)')
    parser.add_argument('--r', type=float, required=True, help='Risk-free rate (annualized, e.g., 0.05)')
    parser.add_argument('--sigma', type=float, required=True, help='Volatility (annualized, e.g., 0.2)')
    parser.add_argument('--option_type', choices=['call', 'put'], required=True, help='Option type')
    parser.add_argument('--N', type=int, default=100, help='Steps for binomial model (default: 100)')
    parser.add_argument('--american', action='store_true', help='Use American option (binomial model only)')

    args = parser.parse_args()

    if args.model == 'black_scholes':
        price = black_scholes_price(args.S, args.K, args.T, args.r, args.sigma, args.option_type)
        print(f"Black-Scholes {args.option_type} price: {price:.4f}")
    elif args.model == 'binomial':
        price = binomial_tree_price(args.S, args.K, args.T, args.r, args.sigma, args.N, args.option_type, args.american)
        print(f"Binomial Tree {args.option_type} price: {price:.4f}")

if __name__ == "__main__":
    main()
