# 📊 Tabela: PCCOTACAOSESICLI

> **Descrição (Oracle):** Tabela de Cadastro dos Clientes de Cotações do SESI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOTACAO | NUMBER(10,0) | Código da cotação. | CHAVE PRIMÁRIA (PK) | [PCCOTACAOSESI](PCCOTACAOSESI.md) |
| CODCLI | NUMBER(6,0) | Código do cliente da cotação. | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ do cliente. | CHAVE PRIMÁRIA (PK) | — |
| APROVADO | VARCHAR2(1) | Informa cliente aprovado ou não. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(2,0) | Código do motivo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
