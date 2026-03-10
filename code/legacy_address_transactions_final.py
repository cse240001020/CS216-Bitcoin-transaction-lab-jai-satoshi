#!/usr/bin/env python3

import subprocess
import time
import json
from decimal import Decimal
from bitcoinrpc.authproxy import AuthServiceProxy


print("=== Bitcoin Legacy (P2PKH) Transaction Lab ===")
print("Starting bitcoind in regtest mode...\n")


# ------------------------------
# 1. Start bitcoind
# ------------------------------

subprocess.run(["bitcoind", "-regtest", "-daemon"])

time.sleep(5)


# ------------------------------
# 2. RPC Credentials (NO COOKIE)
# ------------------------------

rpcuser = "bitcoinuser"
rpcpassword = "strongpassword"


rpc = AuthServiceProxy(
    f"http://{rpcuser}:{rpcpassword}@127.0.0.1:18443"
)

print("Connected to Bitcoin Core RPC\n")


# ------------------------------
# Helper for JSON printing
# ------------------------------

def convert_decimals(obj):

    if isinstance(obj, dict):
        return {k: convert_decimals(v) for k, v in obj.items()}

    elif isinstance(obj, list):
        return [convert_decimals(i) for i in obj]

    elif isinstance(obj, Decimal):
        return float(obj)

    return obj


# ------------------------------
# 3. Create or load wallet
# ------------------------------

wallet_name = "testwallet"

try:
    rpc.createwallet(wallet_name)
    print("Wallet created:", wallet_name)

except Exception:
    rpc.loadwallet(wallet_name)
    print("Wallet loaded:", wallet_name)


rpc = AuthServiceProxy(
    f"http://{rpcuser}:{rpcpassword}@127.0.0.1:18443/wallet/{wallet_name}"
)


# ------------------------------
# 4. Generate addresses
# ------------------------------

print("\nGenerating legacy addresses...\n")

addr_A = rpc.getnewaddress("A", "legacy")
addr_B = rpc.getnewaddress("B", "legacy")
addr_C = rpc.getnewaddress("C", "legacy")

print("Address A:", addr_A)
print("Address B:", addr_B)
print("Address C:", addr_C)


# ------------------------------
# 5. Mine blocks
# ------------------------------

print("\nMining blocks for spendable coins...\n")

mining_addr = rpc.getnewaddress()

rpc.generatetoaddress(101, mining_addr)


# ------------------------------
# 6. Fund address A
# ------------------------------

print("\nFunding address A with 1 BTC...\n")

txid_fund = rpc.sendtoaddress(addr_A, 1)

rpc.generatetoaddress(1, mining_addr)

print("Funding TXID:", txid_fund)


# ------------------------------
# 7. Get UTXO for A
# ------------------------------

utxos_A = rpc.listunspent(1, 9999999, [addr_A])

utxo_A = utxos_A[0]

print("\nUTXO for A:", utxo_A["txid"], "-", utxo_A["amount"], "BTC")


# ------------------------------
# 8. Create A → B transaction
# ------------------------------

inputs = [{
    "txid": utxo_A["txid"],
    "vout": utxo_A["vout"]
}]

send_amount = 0.5
fee = 0.0001

change = float(utxo_A["amount"]) - send_amount - fee

outputs = {
    addr_B: send_amount,
    addr_A: change
}

raw_tx = rpc.createrawtransaction(inputs, outputs)


signed_tx = rpc.signrawtransactionwithwallet(raw_tx)


decoded_tx = rpc.decoderawtransaction(signed_tx["hex"])

print("\n=== Decoded A → B Transaction ===")

print(json.dumps(convert_decimals(decoded_tx), indent=2))


txid_ab = rpc.sendrawtransaction(signed_tx["hex"])

rpc.generatetoaddress(1, mining_addr)

print("\nA → B TXID:", txid_ab)


# ------------------------------
# 9. Get UTXO for B
# ------------------------------

utxos_B = rpc.listunspent(1, 9999999, [addr_B])

utxo_B = utxos_B[0]

print("\nUTXO for B:", utxo_B["txid"], "-", utxo_B["amount"], "BTC")


# ------------------------------
# 10. Create B → C transaction
# ------------------------------

inputs_B = [{
    "txid": utxo_B["txid"],
    "vout": utxo_B["vout"]
}]

send_amount_B = 0.2
fee_B = 0.0001

change_B = float(utxo_B["amount"]) - send_amount_B - fee_B

outputs_B = {
    addr_C: send_amount_B,
    addr_B: change_B
}

raw_tx_B = rpc.createrawtransaction(inputs_B, outputs_B)


signed_tx_B = rpc.signrawtransactionwithwallet(raw_tx_B)


decoded_tx_B = rpc.decoderawtransaction(signed_tx_B["hex"])

print("\n=== Decoded B → C Transaction ===")

print(json.dumps(convert_decimals(decoded_tx_B), indent=2))


txid_bc = rpc.sendrawtransaction(signed_tx_B["hex"])

rpc.generatetoaddress(1, mining_addr)

print("\nB → C TXID:", txid_bc)


# ------------------------------
# Summary
# ------------------------------

print("\n=== Summary ===")

print("Funding TXID:", txid_fund)
print("A → B TXID:", txid_ab)
print("B → C TXID:", txid_bc)

print("\nTransaction chain:")
print("Funding → A")
print("A → B")
print("B → C")

print("\nPart 1 completed successfully!")