# 📊 Tabela: PCFORNECCONTATO

> **Descrição (Oracle):** Tabela p/ Armazenar contatos relacionados ao fornecedor

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNECCONTATO | NUMBER(6,0) | Codigo contato. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Codigo fornecedor. | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| NOME | VARCHAR2(40) | Nome. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(23) | Endereço. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(13) | Bairro. | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Cidade. | CHAVE ESTRANGEIRA (FK) | [PCCIDADE](../outros/PCCIDADE.md) |
| CEP | NUMBER(8,0) | Cep. | OPERACIONAL | — |
| DTANIVERSARIO | DATE | Data aniversario. | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email. | OPERACIONAL | — |
| NEXTELID | VARCHAR2(18) | Telefone nextel. | OPERACIONAL | — |
| FAX | VARCHAR2(20) | Fax. | OPERACIONAL | — |
| CELULAR | VARCHAR2(20) | Celular. | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone. | OPERACIONAL | — |
| CARGOFUNCAO | VARCHAR2(40) | Cargo função. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observação. | OPERACIONAL | — |
| DTALTERACAO | DATE | Data alteração. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data cadastro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
