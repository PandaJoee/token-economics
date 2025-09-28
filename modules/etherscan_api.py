import requests
import datetime

def get_block_number_from_datetime(dt: datetime.datetime, api_key: str) -> int:
    """
    Get the Ethereum block number for a given datetime using Etherscan API.

    Args:
        dt (datetime.datetime): The datetime object (UTC) to query.
        api_key (str): Your Etherscan API key.

    Returns:
        int: The Ethereum block number.
    """
    # Convert datetime to UNIX timestamp
    timestamp = int(dt.timestamp())

    url = (
        "https://api.etherscan.io/v2/api"
        f"?chainid=1"
        f"&module=block"
        f"&action=getblocknobytime"
        f"&timestamp={timestamp}"
        f"&closest=before"
        f"&apikey={api_key}"
    )

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    if "result" not in data:
        raise ValueError(f"Unexpected response: {data}")

    return int(data["result"])



