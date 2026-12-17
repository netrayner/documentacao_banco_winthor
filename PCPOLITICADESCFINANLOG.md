# 📊 Tabela: PCPOLITICADESCFINANLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPOLITICADESC | NUMBER(10,0) | Código da Política de Desconto Financeiro | OPERACIONAL | — |
| CODCLIENTE | NUMBER(6,0) | Cliente Relacionado | OPERACIONAL | — |
| CODPRODUTO | NUMBER(6,0) | Produto Para o desconto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região do cliente | OPERACIONAL | — |
| DTINICIO | DATE | Data de Inicio da Vigencia do desconto | OPERACIONAL | — |
| DTFIM | DATE | Data Final da Vigência do Desconto | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento | OPERACIONAL | — |
| PERDESC | NUMBER(8,2) | Percentual do Desconto | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código do Funcionário de cadastrou a política de desconto | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro da Política | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do Funcionário que alterou a politica | OPERACIONAL | — |
| DTULTALTER | DATE | Data da Alteração | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor para o Desconto Financeiro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
