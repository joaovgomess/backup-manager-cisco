import os
import sys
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
if not CISCO_USER or not CISCO_PASS:
    print("ERRO: As variáveis de ambiente não foram carregadas corretamente do arquivo .env!")
    sys.exit(1)

ios_xe_device = {
    'device_type': 'cisco_xe', 
    'host': CISCO_HOST,
    'username': CISCO_USER,
    'password': CISCO_PASS,
    'port': 22,
}

print("Iniciando tentativa de conexão SSH via carregamento de arquivo .env...")

try:
    connection = ConnectHandler(**ios_xe_device)
    print("Conexão estabelecida com sucesso!")
    
    hostname = connection.find_prompt()
    print(f"Prompt do dispositivo encontrado: {hostname}")
    
    connection.disconnect()
    print("Conexão encerrada com sucesso.")

except NetmikoTimeoutException:
    print("Erro: Tempo limite esgotado.")
except NetmikoAuthenticationException:
    print("Erro: Falha na autenticação. Verifique os dados no arquivo .env.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")