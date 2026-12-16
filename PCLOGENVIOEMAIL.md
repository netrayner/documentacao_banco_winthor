# 📊 Tabela: PCLOGENVIOEMAIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação da nota fiscal | OPERACIONAL | — |
| MOVIMENTO | VARCHAR2(1) | Tipo do movimento (E = Entrada/ S = Saida) | OPERACIONAL | — |
| LISTAEMAILS | VARCHAR2(3500) | Lista de emails informados, no momento do envio | OPERACIONAL | — |
| CODUSUARIOWINTHOR | NUMBER(10,0) | Código do usuário do Winthor que efetuou o envio | OPERACIONAL | — |
| DATAENVIO | DATE | Data de envio do(s) email(s) | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal de onde foi enviado o(s) email(s) | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Maquina de onde foi enviado o(s) email(s) | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(100) | Programa que enviou o(s) email(s) | OPERACIONAL | — |
| OSUSER | VARCHAR2(100) | Usuário do sistema operacinal que enviou o(s) email(s) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
