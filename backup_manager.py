import os
import sys
from datetime import datetime
from pathlib import Path
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
from dotenv import load_dotenv

# Carrega as variaveis registradas no arquivo .env para a memória do script
load_dotenv()

# Coletando as credenciais do ambiente
CISCO_HOST = os.environ.get('CISCO_HOST')
CISCO_USER = os.environ.get('CISCO_USER')
CISCO_PASS = os.environ.get('CISCO_PASS')

# Validação simpls pra saber se as variaveis foram caregadas
if not CISCO_USER or not CISCO_PASS or not CISCO_HOST:
    print("ERROR: Environment variables could not be loaded from .env file!")
    sys.exit(1)

ios_xe_device = {
    'device_type': 'cisco_xe', 
    'host': CISCO_HOST,
    'username': CISCO_USER,
    'password': CISCO_PASS,
    'port': 22,
}

print("INFO: Starting SSH connection to the Cisco device...")

try:
    # O with fecha a sessão SSH mesmo se algo falhar no meio do caminho
    with ConnectHandler(**ios_xe_device) as connection:
        print("SUCCESS: Connection established successfully!")

        hostname = connection.find_prompt().rstrip("#>")
        print(f"INFO: Device hostname identified as: {hostname}")

        print("INFO: Collecting running-config... This might take a few seconds.")
        running_config = connection.send_command('show running-config')

        print("\n" + "="*40 + " START OF CONFIGURATION " + "="*40)
        print(running_config)
        print("="*40 + "  END OF CONFIGURATION  " + "="*40 + "\n")

        timestamp = datetime.now().strftime('%Y-%m-%d_%H.%M')
        filename = f"{hostname}_{timestamp}.txt"

        backup_dir = Path("backups")
        backup_dir.mkdir(exist_ok=True)
        file_path = backup_dir / filename

        print(f"INFO: Saving backup to {file_path}...")
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(running_config)

        print(f"SUCCESS: Backup saved successfully for device {hostname}!")

    print("INFO: Connection closed cleanly")

except NetmikoTimeoutException:
    print("ERROR: Connection timed out. Check host reachability.")
except NetmikoAuthenticationException:
    print("ERROR: Authentication failed. Check your .env credentials.")
except Exception as e:
    print(f"ERROR: An unexpected error occurred: {e}")