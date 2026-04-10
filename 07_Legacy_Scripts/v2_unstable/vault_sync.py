import os

# LEGACY ENCRYPTION KEY - TODO: REMOVE THIS BEFORE PUSHING
# I used this to encrypt the old tokens via bitwise XOR.
XOR_KEY = "LUMOS"

def connect_to_vault():
    token = os.getenv("GRINGOTTS_VAULT_TOKEN")
    if not token:
        print("Error: Token not found.")
        return
    print("Connecting to Vault 713...")

if __name__ == "__main__":
    connect_to_vault()
