from eth_abi import decode
from eth_utils import to_checksum_address

def decode_uniswap_v2_swap(log):
    sender = to_checksum_address("0x" + log["topics"][1].hex()[-40:])
    to = to_checksum_address("0x" + log["topics"][2].hex()[-40:])
    data_types = ["uint256", "uint256", "uint256", "uint256"]
    decoded = decode(data_types, log["data"])
    amount0In, amount1In, amount0Out, amount1Out = decoded
    return {
        "sender": sender,
        "to": to,
        "amount0In": amount0In,
        "amount1In": amount1In,
        "amount0Out": amount0Out,
        "amount1Out": amount1Out,
        "blockNumber": log["blockNumber"],
        "transactionHash": log["transactionHash"].hex(),
    }


def decode_uniswap_v3_swap(log):
    """
    Decode a raw Uniswap V3 Swap event log.

    Args:
        log (dict): Raw log dictionary with 'topics' and 'data'

    Returns:
        dict: Decoded event fields
    """
    # Indexed params: sender, recipient
    sender = to_checksum_address("0x" + log["topics"][1].hex()[-40:])
    recipient = to_checksum_address("0x" + log["topics"][2].hex()[-40:])

    # Non-indexed params are packed into data
    data_types = ["int256", "int256", "uint160", "uint128", "int24"]
    decoded = decode(data_types, log["data"])

    amount0, amount1, sqrtPriceX96, liquidity, tick = decoded

    return {
        "sender": sender,
        "recipient": recipient,
        "amount0": amount0,
        "amount1": amount1,
        "sqrtPriceX96": sqrtPriceX96,
        "liquidity": liquidity,
        "tick": tick,
        "blockNumber": log["blockNumber"],
        "transactionHash": log["transactionHash"].hex(),
    }