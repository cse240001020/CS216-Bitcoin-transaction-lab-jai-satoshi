# CS216-Bitcoin-transaction-lab-jai-satoshi
⚡ CS 216: Bitcoin Transaction Lab

From Command Line to Programming

This repository contains the implementation, analysis, and documentation for the CS 216 Bitcoin Transaction Lab Assignment.

The project demonstrates the lifecycle of Bitcoin transactions in a regtest environment, transitioning from manual bitcoin-cli operations to automated Python RPC scripting.

👤 Team Members (Team: Jai Satoshi)

Harsha Vardhan Bonu – 240001020

Shashvat Sharma - 240005043

Manjeet Kumar - 240041027

Manish Garasiya - 240041026 

🎯 Project Objective

The objective of this assignment is to understand Bitcoin’s UTXO model and Script validation by:
	•	Constructing automated transaction chains
    Funding → A → B → C

    	•	Implementing and comparing:
	•	Legacy transactions (P2PKH)
	•	Nested SegWit transactions (P2SH-P2WPKH)
	•	Debugging Bitcoin Script execution using btcdeb
	•	Measuring the efficiency improvements of Segregated Witness (SegWit) using:
	•	vsize
	•	weight

⚙️ Environment Setup

1️⃣ Configure Bitcoin Core

Your bitcoin.conf file must contain the following configuration.

Location: ~/Library/Application Support/Bitcoin/

Configuration: 
# Network Settings
regtest=1
daemon=1
txindex=1

# RPC Settings
server=1
rpcuser=bitcoinuser
rpcpassword=strongpassword
rpcport=18443
rpcallowip=127.0.0.1

📦 Install Dependencies

Install Python RPC library:
pip install python-bitcoinrpc

Required software:
	•	Bitcoin Core
	•	Python 3.9+
	•	python-bitcoinrpc
	•	btcdeb (Bitcoin Script Debugger)


    🚀 Running the Program

1️⃣ Start Bitcoin Node

Reset the regtest environment and start the daemon.

pkill bitcoind
rm -rf ~/Library/Application\ Support/Bitcoin/regtest
bitcoind -regtest -daemon

Verify the node is running:
bitcoin-cli -regtest getblockchaininfo

🧾 Execute Transaction Scripts

Navigate to the code directory and run:

Part 1 — Legacy Transactions (P2PKH)
 
python3 legacy_address_transactions_final.py

This script:
	•	Creates legacy addresses A, B, C
	•	Funds address A
	•	Creates transactions

    A → B
    B → C 

    Part 2 — SegWit Transactions (P2SH-P2WPKH)

    python3 segwit_address_transactions.py
    This script:
	•	Generates SegWit addresses A′, B′, C′
	•	Creates transaction chain

    A′ → B′
    B′ → C′

    🔍 Script Debugging with btcdeb

To verify Bitcoin Script execution, we used btcdeb.

Example debugging command:
./btcdeb "[304402205fb9... 021d31fef... OP_DUP OP_HASH160 428f66eb... OP_EQUALVERIFY OP_CHECKSIG]"

Observed Stack Transitions:

Step 1-2: Signature and Public Key are pushed onto the stack.

Step 3: OP_DUP duplicates the Public Key.

Step 4: OP_HASH160 turns the top Public Key into a hash.

Step 5: The expected <pubKeyHash> is pushed.

Step 6: OP_EQUALVERIFY ensures the public key belongs to the address owner.

Step 7: OP_CHECKSIG validates the ECDSA signature against the transaction data.

📊 Comparative Analysis

Transaction statistics extracted using decoderawtransaction.
Transaction Type
Size
vsize
Weight
P2PKH (Legacy)
225 bytes
225 vbytes
900
P2SH-P2WPKH (SegWit)
247 bytes
166 vbytes
661

Key Observation

Although SegWit transactions have slightly larger raw size due to P2SH wrapping, they reduce the virtual size by ~26%.

This results in:
	•	Lower transaction fees
	•	Higher block capacity
	•	Improved scalability

📂 Repository Structure
/code: Main Python scripts for Part 1 and Part 2.

/code/btcdeb: Local installation of the script debugger.

report.pdf: Detailed PDF report including screenshots of execution and analysis.

README.md: This instruction file.
