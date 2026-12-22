# 📊 Tabela: PCSERVICOCLIENTEENDERECO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FONTE | VARCHAR2(255) | Fonte de origem deste endereço | OPERACIONAL | — |
| LOGRADOURO | VARCHAR2(255) | Logradouro | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(255) | Complemento do endereço | OPERACIONAL | — |
| NUMERO | VARCHAR2(50) | Número | OPERACIONAL | — |
| BAIRRO | VARCHAR2(255) | Código identificador do serviço | OPERACIONAL | — |
| CIDADE | VARCHAR2(255) | Cidade | OPERACIONAL | — |
| ESTADO | VARCHAR2(255) | Estado | OPERACIONAL | — |
| CEP | VARCHAR2(255) | CEP | OPERACIONAL | — |
| CODIGOIBGE | NUMBER(10,0) | Código ibge | OPERACIONAL | — |
| DATAALTERACAOCADASTRO | DATE | Data de alteração do cadastro de cliente | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Código de identificação do endereço | CHAVE PRIMÁRIA (PK) | — |
| CODCLIENTE | NUMBER(10,0) | Codigo identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](../vendas/PCSERVICOCLIENTE.md) |
| RESPONSAVELALTERACAOCADASTRO | VARCHAR2(255) | Nome do responsavel pela alteração do cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
