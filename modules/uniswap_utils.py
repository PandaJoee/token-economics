
def sqrt_price_x96_to_price(sqrt_price_x96: int, token0_decimals: int, token1_decimals: int) -> float:
    """
    Convert Uniswap V3 sqrtPriceX96 to a price quoted as token1 per token0.

    Args:
        sqrt_price_x96 (int): sqrtPriceX96 value from slot0
        token0_decimals (int): Decimals of token0
        token1_decimals (int): Decimals of token1

    Returns:
        float: Price of 1 token0 in terms of token1
    """
    # scale down from Q64.96 fixed point
    ratio = sqrt_price_x96 / (1 << 96)
    price = (ratio ** 2) * (10 ** (token0_decimals - token1_decimals))
    return price