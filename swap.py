def simulate_swap(amount_in, token_in, reserves, fee):
    reserve_usdc, reserve_eth = reserves
    fee_multiplier = int((1 - fee) * 1000)
    if token_in == 'ETH':
        reserve_in = reserve_eth
        reserve_out = reserve_usdc
    else:
        reserve_in = reserve_usdc
        reserve_out = reserve_eth
    amount_in_with_fee = (amount_in * fee_multiplier) // 1000
    amount_out = (amount_in_with_fee * reserve_out) // (reserve_in + amount_in_with_fee)
    return amount_out

amount_in = 590938840873296854
token_in = 'ETH'
reserves = (26853692230452, 15447018490069568320067)
fee = 0.003

amount_out = simulate_swap(amount_in, token_in, reserves, fee)
print(f"{amount_out}")