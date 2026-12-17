# 📊 Tabela: PCPRECOCESTAC

> **Descrição (Oracle):** Tabela para lançamento de preços fixos para cestas básicas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRECOCESTA | NUMBER(22,0) | Indica o código do preço da cesta. | CHAVE PRIMÁRIA (PK) | — |
| CODPRODACAB | NUMBER(6,0) | Indica o código do produto acabado. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial venda. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Indica o número da região. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Indica o código do plano de pagamento. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de início de vigência. | OPERACIONAL | — |
| DTFIM | DATE | Inica a data final de vigência. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Indica o data de exclusão do preço fixo. | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Indica o funcionário que excluiu o preço fixo. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente venda. | OPERACIONAL | — |
| UTILIZAPRECOFIXOREDE | VARCHAR2(1) | Indica se utiliza preço fixo na rede de clientes?. | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Indica o funcionário que realizou cadastro. | OPERACIONAL | — |
| DTCADASTRO | DATE | Indica a data de cadastro. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Indica o funcionário que realizou última alteração. | OPERACIONAL | — |
| DTULTALTER | DATE | Indica a data da última alteração. | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| DTOFERTAINICIO | DATE | Data inicial da oferta | OPERACIONAL | — |
| DTOFERTAFINAL | DATE | Data final da oferta | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observações da política de preço de cesta. | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
