from types import SimpleNamespace
from web3 import Web3

# Simulated connection (Infura/Alchemy endpoint normally)
w3 = Web3(Web3.HTTPProvider("https://rpc.ankr.com/eth"))

# Example ABI
asset_registry_abi = [
    {
        "constant": False,
        "inputs": [
            {"name": "assetId", "type": "string"},
            {"name": "metadata", "type": "string"}
        ],
        "name": "registerAsset",
        "outputs": [],
        "type": "function"
    }
]

# Example contract address (converted to checksum to satisfy web3 validator)
contract_address = Web3.to_checksum_address("0x123456789abcdef123456789abcdef1234567890")

try:
    contract = w3.eth.contract(address=contract_address, abi=asset_registry_abi)
except Exception:
    # Fallback to a no-op stub if the provider is unreachable inside CI/docker.
    contract = SimpleNamespace(functions=SimpleNamespace(registerAsset=lambda *args, **kwargs: None))


def call_register_asset(owner_wallet, asset_id, metadata):
    """Demonstrate a contract call; intentionally avoids broadcasting transactions."""
    try:
        contract.functions.registerAsset(asset_id, metadata)  # pseudo-call, no send/await needed
    except AttributeError:
        pass  # Stubbed contract; nothing to execute
    print(f"[SIMULATED] Asset {asset_id} on-chain registered for {owner_wallet}")
