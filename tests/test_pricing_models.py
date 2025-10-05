import pytest
from src.black_scholes import black_scholes_price
from src.binomial_tree import binomial_tree_price

def test_black_scholes_call():
    # Example: S=100, K=100, T=1, r=0.05, sigma=0.2, call
    price = black_scholes_price(100, 100, 1, 0.05, 0.2, 'call')
    assert abs(price - 10.4506) < 1e-3

def test_black_scholes_put():
    # Example: S=100, K=100, T=1, r=0.05, sigma=0.2, put
    price = black_scholes_price(100, 100, 1, 0.05, 0.2, 'put')
    assert abs(price - 5.5735) < 1e-3

def test_binomial_tree_call():
    price = binomial_tree_price(100, 100, 1, 0.05, 0.2, N=100, option_type='call', american=True)
    # Should be close to Black-Scholes for European, American >= European
    bs_price = black_scholes_price(100, 100, 1, 0.05, 0.2, 'call')
    assert price >= bs_price - 0.5 and price <= bs_price + 1.0

def test_binomial_tree_put():
    price = binomial_tree_price(100, 100, 1, 0.05, 0.2, N=100, option_type='put', american=True)
    bs_price = black_scholes_price(100, 100, 1, 0.05, 0.2, 'put')
    assert price >= bs_price - 0.5 and price <= bs_price + 1.0
