```python
from web3 import Web3

# Connect to the Base network
rpc_url = "https://mainnet.base.org"
w3 = Web3(Web3.HTTPProvider(rpc_url))

private_key = "YOUR_PRIVATE_KEY"
account = w3.eth.account.from_key(private_key)

contract_address = Web3.to_checksum_address(
    "0x1234567890123456789012345678901234567890"
)

# jamejam contract interaction example
transaction = {
    "to": contract_address,
    "value": 0,
    "gas": 100000,
    "gasPrice": w3.eth.gas_price,
    "nonce": w3.eth.get_transaction_count(account.address),
    "chainId": 8453,  # base mainnet
    "data": "0x"
}

signed_tx = w3.eth.account.sign_transaction(
    transaction,
    private_key
)

print("jamejam signer:", account.address)
print("base transaction signed")
print("Transaction hash preview:")
print(signed_tx.hash.hex())

# Broadcast if needed
# tx_hash = w3.eth.send_raw_transaction(
#     signed_tx.raw_transaction
# )
# print(tx_hash.hex())
```
# Thank you
# Thank you
