# 🗺️ Language Selection / Seleção de Idioma

* [🇬🇧 English Version](#-cisco-ios-xe-automated-configuration--backup-manager)
* [🇧🇷 Versão em Português](#-gerenciador-automatizado-de-configurações-e-backup-cisco-ios-xe)

---

# 🌐 Cisco IOS-XE Automated Configuration & Backup Manager

This project is a NetDevOps automation tool developed in **Python** using the **Netmiko** library. Its core objective is to securely connect to Cisco network equipment via SSH, validate operational status, retrieve the `running-config`, and automatically generate stamped backup files.

---

## ⚡ The Inspiration: Stepping into NetDevOps

As I advance in my network engineering journey, I realized that modern infrastructure demands more than traditional CLI configuration. Managing campus or data center environments device-by-device is no longer scalable. The industry is rapidly moving toward **NetDevOps**—applying software development practices to infrastructure management.

To bridge the gap between traditional networking and programming, I decided to build this automated backup manager. This script serves as my first milestone in infrastructure automation, designed to help me master programming workflows, interact with live network sandboxes, and treat network state as code.

---

## 🎯 Project Objectives

Beyond creating a useful disaster recovery tool, the primary goal of this repository is to track and showcase my foundational evolution in NetDevOps, focusing on:

* **Network Automation with Netmiko:** Gaining hands-on experience with the industry-standard library for multi-vendor network automation, mastering SSH session handling, and programmatic terminal interaction.
* **Environment Variables & Security:** Implementing enterprise-level security by using `python-dotenv` to inject sensitive parameters. No passwords, IPs, or credentials are ever exposed or hardcoded into the source code, preventing credential leaks on GitHub.
* **Dry Run Validation & Verbose Output:** Implementing a logging architecture where the terminal outputs a visual stream of the network configuration before committing it to disk, facilitating easy debugging and staging.
* **Cross-Platform File Handling:** Utilizing Python's native `pathlib` and `datetime` to build a highly adaptable script that automatically formats file naming structures with time-stamped parameters, ensuring compatibility across both Windows and Linux environments.
* **Virtual Environment Management:** Following Python best practices by strictly isolating all external requirements within a `.venv` container, ensuring zero pollution of the local OS environment.

---

## 🧩 Features

* Establishes secure SSH connections to Cisco IOS-XE devices.
* Programmatically extracts target hostnames directly from the active command prompt.
* Outputs the live `running-config` directly into the terminal for real-time validation.
* Saves structured backup copies automatically named with data parameters (`hostname_YYYYMMDD_HHMM.txt`).
* Features comprehensive error-handling blocks to intercept SSH connection timeouts and authentication failures without breaking execution.

---

## 🚀 How to Run the Project

Follow these steps to set up the environment and run this automation script locally:

### 1. Access the Cisco DevNet Sandbox
This project interacts with live Cisco hardware. We utilize the free, public **Cisco IOS-XE on Catalyst 9000 Always-On** environment:
* Access the [Cisco DevNet Sandbox Catalog](https://sandbox.cisco.com/).
* Authenticate and locate the **Catalyst 9000 Always-On Sandbox**.
* Launch the sandbox and retrieve your unique **Username**, **Password**, and **Host URL** from the portal's I/O Tab.

### 2. Clone the Repository
```bash
git clone [https://github.com/joaovgomess/gerenciador-backup-cisco](https://github.com/joaovgomess/gerenciador-backup-cisco)
cd gerenciador-backup-cisco
```

### 3. Initialize and Activate the Virtual Environment
Ensure you are using your preferred terminal (such as Git Bash) inside your project directory:
```bash
# Create the environment
python -m venv .venv

# Activate the environment (Git Bash / Linux / macOS)
source .venv/Scripts/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup your Protected Credentials
Create a file named .env in the root directory of your project (this file is automatically ignored by .gitignore). Fill it with the live parameters obtained from your Cisco DevNet session:
```bash
CISCO_HOST=devnetsandboxiosxec9k.cisco.com
CISCO_USER=your_unique_sandbox_username
CISCO_PASS=your_unique_sandbox_password
```

### 6. Execute the Automation Script
Run the Python script from your terminal:
```bash
python backup_manager.py
```
Watch the real-time terminal output fetch the configuration, log successful connection states, and check your local /backups directory to view your structured configuration files!

---

# 🌐 Gerenciador Automatizado de Configurações e Backup (Cisco IOS-XE)

Este projeto é uma ferramenta de automação de NetDevOps desenvolvida em **Python** utilizando a biblioteca **Netmiko**. Seu objetivo principal é conectar de forma segura a equipamentos de rede Cisco via SSH, validar o status operacional, coletar o `running-config` e gerar automaticamente arquivos de backup com carimbo de data/hora.

---

## ⚡ A Inspiração: Dando os Primeiros Passos em NetDevOps

À medida que avanço na minha jornada em engenharia de redes, percebi que a infraestrutura moderna exige mais do que a configuração tradicional via CLI. Gerenciar ambientes de campus ou data centers dispositivo por dispositivo não é mais escalável. O mercado está se movendo rapidamente em direção ao **NetDevOps** — aplicando práticas de desenvolvimento de software ao gerenciamento de infraestrutura.

Para diminuir a distância entre as redes tradicionais e a programação, decidi construir este gerenciador de backup automatizado. Este script serve como meu primeiro marco em automação de infraestrutura, projetado para me ajudar a dominar fluxos de trabalho de programação, interagir com sandboxes de redes reais e tratar o estado da rede como código.

---

## 🎯 Objetivos do Projeto

Além de criar uma ferramenta útil para recuperação de desastres (Disaster Recovery), o objetivo principal deste repositório é registrar e demonstrar minha evolução fundamental em NetDevOps, focando em:

* **Automação de Redes com Netmiko:** Ganhar experiência prática com a biblioteca que é padrão de mercado para automação de redes multi-vendor, dominando o tratamento de sessões SSH e interação programática via terminal.
* **Variáveis de Ambiente e Segurança:** Implementar segurança em nível corporativo usando `python-dotenv` para injetar parâmetros sensíveis. Senhas, IPs ou credenciais nunca são expostos ou fixados diretamente no código-fonte, evitando o vazamento de credenciais no GitHub.
* **Validação Dry Run e Modo Verbose:** Implementar uma arquitetura de logs onde o terminal exibe o fluxo visual da configuração de rede antes de salvá-la em disco, facilitando a depuração e os testes.
* **Manipulação de Arquivos Multiplataforma:** Utilizar as bibliotecas nativas `pathlib` e `datetime` do Python para construir um script altamente adaptável que formata automaticamente a estrutura de nomes dos arquivos com parâmetros de data/hora, garantindo compatibilidade tanto em ambientes Windows quanto Linux.
* **Gerenciamento de Ambiente Virtual:** Seguir as melhores práticas de Python, isolando estritamente todos os requisitos externos dentro de um container `.venv`, garantindo que o sistema operacional local não seja poluído.

---

## 🧩 Funcionalidades

* Estabelece conexões SSH seguras com dispositivos Cisco IOS-XE.
* Extrai programaticamente os hostnames dos alvos direto do prompt de comando ativo.
* Exibe o `running-config` em tempo real diretamente no terminal para validação rápida.
* Salva cópias de backup estruturadas e nomeadas automaticamente com parâmetros de data (`hostname_AAAAMMDD_HHMM.txt`).
* Possui blocos abrangentes de tratamento de erros para interceptar timeouts de conexão SSH e falhas de autenticação sem interromper a execução do script.

---

## 🚀 Como Executar o Projeto

Siga estes passos para configurar o ambiente e executar este script de automação localmente:

### 1. Acesse o Cisco DevNet Sandbox
Este projeto interage com hardwares reais da Cisco. Nós utilizamos o ambiente gratuito e público **Cisco IOS-XE on Catalyst 9000 Always-On**:
* Acesse o [Cisco DevNet Sandbox Catalog](https://sandbox.cisco.com/).
* Faça a autenticação e localize o **Catalyst 9000 Always-On Sandbox**.
* Inicie a sandbox e copie seu **Username**, **Password** e a **Host URL** exclusivos que serão exibidos na aba I/O do portal.

### 2. Clone o Repositório
```bash
git clone [https://github.com/joaovgomess/gerenciador-backup-cisco](https://github.com/joaovgomess/gerenciador-backup-cisco)
cd gerenciador-backup-cisco
```

### 3. Inicialize e Ative o Ambiente Virtual
```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente virtual (Git Bash / Linux / macOS)
source .venv/Scripts/activate
```

### 4. Instale as Dependências
```bash
pip install -r requirements.txt
```

### 5. Configure suas Credenciais Protegidas
Crie un arquivo chamado .env na raiz do seu projeto (este arquivo é automaticamente ignorado pelo .gitignore). Preencha-o com os parâmetros gerados na sua sessão do Cisco DevNet:
```bash
CISCO_HOST=devnetsandboxiosxec9k.cisco.com
CISCO_USER=seu_usuario_exclusivo_da_sandbox
CISCO_PASS=sua_senha_exclusiva_da_sandbox
```

### 6. Execute o Script de Automação
```bash
python backup_manager.py
```
Acompanhe a saída em tempo real no terminal buscando a configuração, registrando os estados de conexão bem-sucedidos e verifique o seu diretório local /backups para visualizar seus arquivos de configuração estruturados!
