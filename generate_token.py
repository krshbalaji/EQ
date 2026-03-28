from dotenv import load_dotenv
import os
from fyers_auth import FyersAuth

load_dotenv()

auth = FyersAuth()

print("\n🔗 Open this URL in browser:\n")
print(auth.get_auth_url())

auth_code = input("\nPaste AUTH CODE here: ")

response = auth.generate_token(auth_code)

print("\n✅ Token Response:\n")
print(response)