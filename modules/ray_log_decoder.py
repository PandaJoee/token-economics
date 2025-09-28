import base64
from construct import Struct, Int8ul, Int64ul

# Define LogType Enum
class LogType:
    INIT = 0
    DEPOSIT = 1
    WITHDRAW = 2
    SWAP_BASE_IN = 3
    SWAP_BASE_OUT = 4

# Define SwapBaseIn Log Structure
SwapBaseInLog = Struct(
    "log_type" / Int8ul,
    "amount_in" / Int64ul,
    "minimum_out" / Int64ul,
    "direction" / Int64ul,
    "user_source" / Int64ul,
    "pool_coin" / Int64ul,
    "pool_pc" / Int64ul,
    "out_amount" / Int64ul
)

# Define SwapBaseOut Log Structure
SwapBaseOutLog = Struct(
    "log_type" / Int8ul,
    "max_in" / Int64ul,
    "amount_out" / Int64ul,
    "direction" / Int64ul,
    "user_source" / Int64ul,
    "pool_coin" / Int64ul,
    "pool_pc" / Int64ul,
    "deduct_in" / Int64ul
)

# Define DepositLog (with 128-bit integer as two 64-bit values)
DepositLog = Struct(
    "log_type" / Int8ul,
    "max_coin" / Int64ul,
    "max_pc" / Int64ul,
    "base" / Int64ul,
    "pool_coin" / Int64ul,
    "pool_pc" / Int64ul,
    "pool_lp" / Int64ul,
    "calc_pnl_x_low" / Int64ul,  # Lower 64 bits of 128-bit int
    "calc_pnl_x_high" / Int64ul,  # Upper 64 bits of 128-bit int
    "calc_pnl_y_low" / Int64ul,
    "calc_pnl_y_high" / Int64ul,
    "deduct_coin" / Int64ul,
    "deduct_pc" / Int64ul,
    "mint_lp" / Int64ul
)

# Mapping LogType to Struct
LOG_STRUCTS = {
    LogType.SWAP_BASE_IN: SwapBaseInLog,
    LogType.SWAP_BASE_OUT: SwapBaseOutLog,
    LogType.DEPOSIT: DepositLog,
}

# Decode function
def decode_ray_log(log_str: str):
    # Remove "ray_log: " prefix if present
    log_str = log_str.replace("ray_log: ", "").strip()

    # Base64 decode
    log_bytes = base64.b64decode(log_str)

    # Identify LogType from first byte
    log_type = log_bytes[0]

    # Deserialize using corresponding struct
    if log_type in LOG_STRUCTS:
        decoded_log = LOG_STRUCTS[log_type].parse(log_bytes)
        return decoded_log
    else:
        print(f"Unknown Log Type: {log_type}")