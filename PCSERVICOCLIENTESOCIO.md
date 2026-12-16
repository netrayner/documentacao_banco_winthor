# 📊 Tabela: PCSERVICOCLIENTESOCIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RAZAOSOCIAL | VARCHAR2(255) | Razão social do sócio | OPERACIONAL | — |
| CAPITALINVESTIDO | VARCHAR2(255) | Capital investido | OPERACIONAL | — |
| CNPJ | VARCHAR2(50) | CNPJ | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Codigo Identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](PCSERVICOCLIENTE.md) |
| CODSOCIO | NUMBER(10,0) | Código de identificação do endereço | CHAVE PRIMÁRIA (PK) | — |
| REGISTRO | VARCHAR2(50) | Registro do cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
