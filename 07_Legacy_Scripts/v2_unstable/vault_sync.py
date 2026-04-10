import os

def connect_to_vault():
    # Token is now safely loaded from environment variables. I am not an idiot.
    token = os.getenv("GRINGOTTS_VAULT_TOKEN")
    if not token:
        print("Error: Token not found.")
        return
    print("Connecting to Vault 713...")

if __name__ == "__main__":
    connect_to_vault()
