# 📊 Tabela: PCPOLITICADESCVALOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPOLITICADESC | NUMBER(10,0) | Código da Política de Desconto por Valor de Pedido. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial (opcional). | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da Região (opcional). | OPERACIONAL | — |
| DTINICIO | DATE | Data de Início do Período de Vigência (opcional). | OPERACIONAL | — |
| DTFIM | DATE | Data Final do Período de Vigência (opcional). | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção. | OPERACIONAL | — |
| VLMINVENDA | NUMBER(14,2) | Valor mínimo de venda para a faixa. | OPERACIONAL | — |
| VLMAXVENDA | NUMBER(14,2) | Valor máximo de venda para a faixa. | OPERACIONAL | — |
| PERDESC | NUMBER(8,2) | Percentual de Desconto. | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código do funcionário que criou a faixa da política de desconto por valor de pedido. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de criação da Faixa: gravar data e hora. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do último funcionário que alterou a política de desconto por valor de pedido. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração na política de desconto por valor de pedido. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
