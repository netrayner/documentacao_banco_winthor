# 📊 Tabela: PCPEDIFVCESTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(12,0) | Número do pedido no RCA | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | CNPJ ou CPF do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(6,0) | Código do Usuário | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Data de abertura do pedido no dispositivo móvel | CHAVE PRIMÁRIA (PK) | — |
| CODPRODACAB | NUMBER(6,0) | Código do produto acabado | CHAVE PRIMÁRIA (PK) | — |
| CODPRODMP | NUMBER(6,0) | Código do produto matéria-prima | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Código de barras / EAN do produto | CHAVE PRIMÁRIA (PK) | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Número Receituário Agrícola | OPERACIONAL | — |
| NUMSEQCODPRODACAB | NUMBER(20,0) | Número sequencial do produto acabado | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
