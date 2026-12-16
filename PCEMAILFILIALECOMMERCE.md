# 📊 Tabela: PCEMAILFILIALECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| HOST | VARCHAR2(50) | Informação do host | OPERACIONAL | — |
| PORTA | NUMBER(10,0) | Informação da porta | OPERACIONAL | — |
| USUARIO | VARCHAR2(150) | Infomação do usuário | OPERACIONAL | — |
| SENHA | VARCHAR2(50) | Informação da senha | OPERACIONAL | — |
| NOME | VARCHAR2(50) | Informação de nome | OPERACIONAL | — |
| EMAILSCOPIA | CLOB | Emails que serão copiados | OPERACIONAL | — |
| FILIALID | NUMBER(10,0) | Identificador da filial ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| TLS | NUMBER(1,0) | Identifica se usa TLS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
