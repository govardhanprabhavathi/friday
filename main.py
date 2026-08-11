import os
from dotenv import load_dotenv

from interfaces.cli import run_cli

def main():
    print("Initializing Friday...")
    load_dotenv()
    
    run_cli()

if __name__ == "__main__":
    main()
