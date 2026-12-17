# 🛡️ Estudo Prático: Simulação de Ransomware, Keylogger e Estratégias de Defesa

Projeto desenvolvido para o **Bootcamp de Cibersegurança da [DIO](https://dio.me)**. O objetivo é compreender o funcionamento teórico e prático de ameaças comuns em ambiente controlado e isolado, além de documentar estratégias eficazes de prevenção, detecção e resposta.

> ⚠️ **Aviso Ético:** Todo o conteúdo e experimentos descritos neste repositório têm finalidade exclusivamente educacional e foram executados em ambiente de laboratório isolado (máquinas virtuais sem acesso à rede externa).

---

## 📌 Sumário
- [Objetivos de Aprendizagem](#-objetivos-de-aprendizagem)
- [Estrutura do Repositório](#-estrutura-do-repositório)
- [Cenários Estudados](#-cenários-estudados)
  - [1. Ransomware Simulado](#1-ransomware-simulado)
  - [2. Keylogger Simulado](#2-keylogger-simulado)
- [Reflexão sobre Defesa e Prevenção](#️-reflexão-sobre-defesa-e-prevenção)
- [Lições Aprendidas](#-lições-aprendidas)
- [Referências](#-referências)

---

## 🎯 Objetivos de Aprendizagem
- Compreender o ciclo de funcionamento de **Ransomwares** e **Keyloggers**.
- Identificar como essas ameaças exploram vulnerabilidades técnicas e o fator humano.
- Documentar estratégias de defesa em camadas para mitigar esses riscos.

---

## 📁 Estrutura do Repositório

```text
├── images/
|   |── encrypt.png
|   |── arquivos_criptografados.png
|   |── decrypt.png
|   |── arquivos_descriptografados.png
|   |── keylogger_start.png
|   |── keylogger_email.png
|   |── email_recebido_1.png
|   |── email_recebido_2.png
├── scripts/
|   |── encrypt.py
|   |── decrypt.py
|   |── keylogger.py
└── README.md
```

---

## 🔍 Cenários Estudados

### 1. Ransomware Simulado
* **Conceito:** Malware que utiliza criptografia para bloquear o acesso aos arquivos da vítima, exigindo um resgate para liberar a chave de descriptografia.
* **Implementação e Comportamento:**
  O código do ransomware foi escrito em Python, utilizando o módulo de criptografia **Fernet**. Trata-se de uma forma de **criptografia simétrica**, ou seja, a mesma chave usada para criptografar é utilizada para descriptografar os dados.

#### Execução
Para executar o script, com o arquivo `encrypt.py` dentro da pasta alvo, basta rodar no terminal:
```bash
python encrypt.py
```
Uma chave será gerada e os arquivos contidos na pasta serão criptografados, recebendo o sufixo `.locked` após a extensão original e tornando-se ilegíveis. Em seguida, uma mensagem de resgate (`LEIA-ME.txt`) ficará disponível na pasta.

<img src="/images/encrypt.png" width="600">
<img src="/images/arquivos_criptografados.png" width="600">

#### Recuperação dos arquivos
Para restaurar os arquivos, execute o script `decrypt.py` dentro da mesma pasta alvo (com o arquivo da chave presente no diretório):
```bash
python decrypt.py
```
Ao informar a senha de restauração (`crypto`) quando solicitado, os arquivos são restaurados, removendo o sufixo `.locked` e retornando ao formato original.

<img src="/images/decrypt.png" width="600">
<img src="/images/arquivos_descriptografados.png" width="600">

### 2. Keylogger Simulado
* **Conceito:** Malware espião (*spyware*) que intercepta e registra as teclas digitadas pelo usuário, podendo enviar esses dados para um atacante.
* **Implementação e Comportamento:**
  Este keylogger simulado, também desenvolvido em Python, utiliza os módulos `datetime`, `smtplib` e `pynput`.
  
  Após ser executado, o script fica escutando os acionamentos do teclado. Cada tecla pressionada tem seu valor inserido em um *buffer* na memória; quando esse *buffer* atinge o limite definido, um e-mail é disparado para o endereço configurado e o registro em memória é limpo após o envio.

#### Configuração
As variáveis `server_url`, `port`, `email` e `password` devem ser preenchidas com os dados do serviço de e-mail de teste que receberá os registros:

```python
server_url = "smtp.dominio.com"
port = 465
email = "seuemail@dominio.com"
password = "sua_senha_de_app"
```

#### Execução
No terminal, execute o script:
```bash
python keylogger.py
```
O monitoramento é iniciado e os eventos do teclado passam a ser capturados em segundo plano.

<img src="/images/keylogger_start.png" width="600">
<img src="/images/keylogger_email.png" width="600">

E-mail recebido com o log:

<img src="/images/email_recebido_1.png" width="600">
<img src="/images/email_recebido_2.png" width="600">

---

## 🛡️ Reflexão sobre Defesa e Prevenção

A melhor forma de combater malwares é aplicar a **defesa em camadas** (várias barreiras juntas, para que se uma falhar, outra segure o ataque):

1. **Antivírus e EDR (Detecção e Resposta em Endpoints):**
   - Antivírus modernos não olham apenas assinaturas conhecidas, mas também **comportamentos suspeitos** (como um programa tentando criptografar dezenas de arquivos rapidamente ou tentando interceptar o teclado).
2. **Firewall e Monitoramento de Rede:**
   - Um firewall bem configurado bloqueia conexões de saída não autorizadas, impedindo que um keylogger consiga enviar os dados capturados para fora da rede.
3. **Sandboxing (Ambiente Isolado):**
   - Executar arquivos desconhecidos dentro de uma *sandbox* (uma "caixa de areia" isolada do sistema principal) permite observar o comportamento do arquivo sem colocar os dados reais em risco.
4. **Backups Seguros (Regra 3-2-1):**
   - Contra Ransomware, o backup é a defesa definitiva: manter cópias em locais diferentes e **desconectadas da rede** garante a recuperação dos dados sem precisar pagar resgate.
5. **Conscientização do Usuário:**
   - A maioria das infecções começa com engenharia social (e-mails falsos, links suspeitos ou anexos maliciosos). Treinar pessoas para desconfiar de remetentes e evitar softwares piratas fecha a principal porta de entrada.

---

## 🧠 Lições Aprendidas

1. **Simplicidade técnica vs. Impacto real:**  
   Mesmo scripts curtos em Python (usando bibliotecas padrão ou populares como `cryptography` e `pynput`) conseguem simular o comportamento central de ameaças reais. Isso mostra por que a segurança não pode depender apenas da complexidade do código do atacante, mas sim de boas defesas no ambiente.

2. **Operação em memória e evasão:**  
   Observar como um keylogger pode armazenar dados apenas em memória (*buffer*) antes de enviá-los pela rede ajuda a entender por que antivírus baseados somente em arquivos no disco não são suficientes — é essencial monitorar processos e tráfego de saída (Firewall/EDR).

3. **A importância dos backups offline:**  
   Na prática com o ransomware simulado, fica evidente que, sem a chave de descriptografia, a recuperação dos arquivos é inviável. Ter cópias de segurança isoladas da rede (regra 3-2-1) é a garantia mais eficaz contra perda de dados.

4. **O fator humano continua sendo crítico:**  
   Ferramentas e scripts só executam se encontrarem uma porta de entrada. A conscientização dos usuários contra *phishing* e downloads não confiáveis é a primeira e mais importante linha de defesa.

---

## 📚 Referências

Os scripts e experimentos deste estudo tiveram como base conceitual e estrutural os materiais do bootcamp e os seguintes conteúdos audiovisuais, adaptados e testados em ambiente isolado:

- **DIO (Digital Innovation One):** Material didático e orientações do *Bootcamp de Cibersegurança*.
- **HackStation:** *KEYL0GG€R: Como Fazer e Observar Tudo... | Malware #05*. YouTube. Disponível em: <https://www.youtube.com/watch?v=NfNmaHw-9RY>
- **Cyph3r:** *Desenvolvendo um Keylogger em Python*. YouTube. Disponível em: <https://youtu.be/thRLCJxErbk?si=thO4tBjN1DJcJfFk>
- **Douglas Lockshield:** *Eu criei um MALWARE com Python (é MUITO fácil!!)*. YouTube. Disponível em: <https://www.youtube.com/watch?v=rPnkrvINXD0>
