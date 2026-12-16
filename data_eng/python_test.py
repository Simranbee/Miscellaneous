import os
from dotenv import load_dotenv

load_dotenv()
city = os.getenv('MY_CITY', 'unknown')
print(f"My city is: {city}")