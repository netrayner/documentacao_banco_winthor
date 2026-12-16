# 📊 Tabela: PCLOGENVIOEMAILSERVIDOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número de transação | OPERACIONAL | — |
| DATAEMISSAO | DATE | Date de emissão do danfe | OPERACIONAL | — |
| MOVIMENTO | VARCHAR2(1) | Tipo de movimento do danfe (E - Entrada ou S - Saída) | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave de acesso | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número de carregamento | OPERACIONAL | — |
| DATAENVIO | DATE | Data de envio do email | OPERACIONAL | — |
| EMAIL | VARCHAR2(300) | Email | OPERACIONAL | — |
| DIRETORIO | VARCHAR2(100) | Diretorio aonde foi gravado o pdf | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Máquina | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(100) | Rotina emissora | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuário da maquina | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Código | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
