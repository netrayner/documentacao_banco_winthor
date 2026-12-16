# 📊 Tabela: PCAUTORIZXML

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(1) | Define se o cadastro é um Cliente 'C' ou Fornecedor 'F' | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(6,0) | Código do Fornecedor ou cliente de acordo com o TIPO | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOPESSOA | VARCHAR2(1) | Tipo de pessoa Física ou Jurídica | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CGC ou CPF de acordo com o TIPO de pessoa | CHAVE PRIMÁRIA (PK) | — |
| RAZAOSOCIAL | VARCHAR2(60) | Razão Social | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(60) | Descrição | OPERACIONAL | — |
| CODFORNECPRODVENDA | NUMBER(6,0) | Cód. Fornecedor do produto na venda | OPERACIONAL | — |
| CODFORNECAUTORIZADO | NUMBER(6,0) | Cód. Fornecedor autorizado a fazer download do xml | OPERACIONAL | — |
| CGCAUTORIZAXML | VARCHAR2(14) | CNPJ/CPF do autorizado a baixar XML | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
