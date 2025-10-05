import numpy as np

def binomial_tree_price(S, K, T, r, sigma, N=100, option_type='call', american=True):
    """
    Price an option using the Binomial Tree model.

    Parameters:
        S (float): Spot price of the underlying asset
        K (float): Strike price
        T (float): Time to maturity (in years)
        r (float): Risk-free interest rate (annualized)
        sigma (float): Volatility of the underlying asset (annualized)
        N (int): Number of time steps
        option_type (str): 'call' or 'put'
        american (bool): True for American option, False for European

    Returns:
        float: Option price
    """
    dt = T / N
    u = np.exp(sigma * np.sqrt(dt))
    d = 1 / u
    p = (np.exp(r * dt) - d) / (u - d)
    discount = np.exp(-r * dt)

    # Initialize asset prices at maturity
    ST = np.array([S * (u ** j) * (d ** (N - j)) for j in range(N + 1)])

    if option_type == 'call':
        payoff = np.maximum(ST - K, 0)
    elif option_type == 'put':
        payoff = np.maximum(K - ST, 0)
    else:
        raise ValueError("option_type must be 'call' or 'put'.")

    # Backward induction
    for i in range(N - 1, -1, -1):
        payoff = discount * (p * payoff[1:] + (1 - p) * payoff[:-1])
        if american:
            # Calculate asset prices at this step
            ST_i = np.array([S * (u ** j) * (d ** (i - j)) for j in range(i + 1)])
            if option_type == 'call':
                payoff = np.maximum(payoff, ST_i - K)
            else:
                payoff = np.maximum(payoff, K - ST_i)

    return payoff[0]
