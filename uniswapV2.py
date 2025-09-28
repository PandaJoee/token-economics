from web3 import Web3, HTTPProvider
import json
import os
from dotenv import load_dotenv
from modules import get_block_number_from_datetime

load_dotenv()
url = os.getenv("ETH_URL", "https://eth-mainnet.g.alchemy.com/v2/YAQmZEnzaU_HLjnyCFvXX")
api_key = os.getenv("ETHERSCAN_API_KEY", "F1XTHQPGSC7GRUAQMG35Q9UU161ZEC2935")
web3 = Web3(HTTPProvider(url))

with open("abi_json/v2_pool", "r", encoding="utf-8") as f:
    abi_pair = json.load(f)

pair_address = Web3.to_checksum_address('0x4028DAAC072e492d34a3Afdbef0ba7e35D8b55C4')
contract_pair = web3.eth.contract(address=pair_address, abi=abi_pair)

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
    reserves = contract_pair.functions.getReserves().call(block_identifier=blockNo)
    reserve0 = reserves[0]/(10**token0_decimals)
    reserve1 = reserves[1]/(10**token1_decimals)
    price = reserve1/reserve0
    liquidity = reserve1
    result.append({'datetime': t, 'block': blockNo, 'price': price, 'liquidity': liquidity})

import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame(result)
plt.figure(figsize=(12,6))
plt.subplot(2,1,1)
plt.plot(df['datetime'], df['price'])
plt.title("stETH/WETH Price (Uniswap V2)")
plt.ylabel("Price (WETH per stETH)")
plt.subplot(2,1,2)
plt.plot(df['datetime'], df['liquidity'])
plt.title("Pool Liquidity")
plt.ylabel("Liquidity (WETH)")
plt.tight_layout()
plt.show()