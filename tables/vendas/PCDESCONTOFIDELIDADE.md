# 📊 Tabela: PCDESCONTOFIDELIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFIDELIDADE | NUMBER(6,0) | Código sequencial do cadastro. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| CODSECAO | NUMBER(6,0) | Código da seção | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento. | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da categoria. | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Código da subcategoria. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente. | OPERACIONAL | — |
| CODCLICONVENIO | NUMBER(6,0) | Código do convenio. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do vendedor. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(10,4) | Valor do desconto. | OPERACIONAL | — |
| PERCDESCONTO | NUMBER(10,2) | Percentual de desconto. | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial da vigência da fidelidade. | OPERACIONAL | — |
| DTFINAL | DATE | Data final da vigência da fidelidade. | OPERACIONAL | — |
| APLICARAUTOMATICO | VARCHAR2(1) | Aplicar desconto automaticamente. | OPERACIONAL | — |
| FISCALCAIXA | VARCHAR2(1) | Somente o fiscal de caixa pode aplicar o desconto. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(4,0) | Código do funcionário que excluiu | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código seção | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Coluna de identifição de alteração para integracao com PDV Supermercados | OPERACIONAL | — |
| PERCCASHBACK | NUMBER(5,3) | Percentual de cashback da campanha de desconto de fidelidade. | OPERACIONAL | — |
| PRECOCASHBACK | NUMBER(18,6) | Preço do produto em campanha que gera cashback | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(6,0) | Código do parceiro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
