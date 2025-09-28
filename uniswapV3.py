from web3 import Web3, HTTPProvider
import json
import os
from dotenv import load_dotenv
from modules import sqrt_price_x96_to_price, get_block_number_from_datetime

load_dotenv()
url = os.getenv("ETH_URL", "https://eth-mainnet.g.alchemy.com/v2/YAQmZEnzaU_HLjnyCFvXX")
api_key = os.getenv("ETHERSCAN_API_KEY", "F1XTHQPGSC7GRUAQMG35Q9UU161ZEC2935")
web3 = Web3(HTTPProvider(url))

with open("abi_json/v3_pool", "r", encoding="utf-8") as f:
    pool_abi = json.load(f)

pool_address = Web3.to_checksum_address('0xBE80225f09645f172B079394312220637C440A63')
pool_contract = web3.eth.contract(address=pool_address, abi=pool_abi)

token0_decimals = 18
token1_decimals = 18

import datetime

start = datetime.datetime(2024,8,4)
end = datetime.datetime(2024,8,6)
hours = int((end-start).total_seconds()/3600)+1

result = []
for i in range(hours):
    t = start + datetime.timedelta(hours=i)
    blockNo = get_block_number_from_datetime(t, api_key)
    slot0 = pool_contract.functions.slot0().call(block_identifier=blockNo)
    sqrt_price_x96 = slot0[0]
    price = sqrt_price_x96_to_price(sqrt_price_x96, token0_decimals, token1_decimals)
    liquidity = pool_contract.functions.liquidity().call(block_identifier=blockNo)
    result.append({'datetime': t, 'block': blockNo, 'price': price, 'liquidity': liquidity})

import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame(result)
plt.figure(figsize=(12,6))
plt.subplot(2,1,1)
plt.plot(df['datetime'], df['price'])
plt.title("ezETH/WETH Price (Uniswap V3)")
plt.ylabel("Price (WETH per ezETH)")
plt.subplot(2,1,2)
plt.plot(df['datetime'], df['liquidity'])
plt.title("Pool Liquidity")
plt.ylabel("Current Range Liquidity")
plt.tight_layout()
plt.show()