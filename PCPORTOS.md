# 📊 Tabela: PCPORTOS

> **Descrição (Oracle):** Tabela de Cadastro de Portos.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPORTO | NUMBER(10,0) | Código do Porto. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição do Porto. | OPERACIONAL | — |
| SIGLA | VARCHAR2(5) | Sigla do Porto. | OPERACIONAL | — |
| CODSISCOMEX | NUMBER(10,0) | Código SISCOMEX do Porto. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço do Porto. | OPERACIONAL | — |
| CODCIDADE | NUMBER(10,0) | Cidade do Porto. | OPERACIONAL | — |
| UF | VARCHAR2(2) | Estado do Porto. | OPERACIONAL | — |
| CEP | NUMBER(8,0) | CEP do Porto. | OPERACIONAL | — |
| CODPAIS | NUMBER(10,0) | País do Porto. | OPERACIONAL | — |
| TELEFONE | NUMBER(10,0) | Telefone do Porto. | OPERACIONAL | — |
| FAX | NUMBER(10,0) | Fax do Porto. | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email do Porto. | OPERACIONAL | — |
| CONTATO | VARCHAR2(40) | Contato do Porto. | OPERACIONAL | — |
| UNRECFEDNOME | VARCHAR2(40) | Nome da Unidade da Receita Federal do Porto. | OPERACIONAL | — |
| UNRECFEDSIGLA | VARCHAR2(5) | Sigla da Unidade da Receita Federal do Porto. | OPERACIONAL | — |
| UNRECFEDCODSISCOMEX | NUMBER(10,0) | Código SISCOMEX da Unidade da Receita Federal do Porto. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor responsável pelo armazém alfandegário | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(60) | Razão Social. | OPERACIONAL | — |
| IE | VARCHAR2(14) | Inscrição Estadual. | OPERACIONAL | — |
| CNPJ_CPF | VARCHAR2(14) | Cnpj ou CPF. | OPERACIONAL | — |
| NUMERO | VARCHAR2(60) | Número do Porto. | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(60) | Complemento do Porto. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(60) | Bairro do Porto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
