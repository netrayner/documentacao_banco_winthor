# 📊 Tabela: PCPRECOCESTAI

> **Descrição (Oracle):** Tabela para lançamento de itens de preços fixos para cestas básicas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRECOCESTA | NUMBER(10,0) | Indica o código do preço da cesta. | OPERACIONAL | — |
| CODPRODACAB | NUMBER(6,0) | Indica o código do produto acabado. | OPERACIONAL | — |
| CODPRODMP | NUMBER(6,0) | Indica o código do produto matéria-prima. | OPERACIONAL | — |
| PRECOFIXO | NUMBER(18,6) | Indica o preço fixo. | OPERACIONAL | — |
| PERCDESC | NUMBER(18,6) | Percentual de desconto concedido em uma embalagem da cesta ou kit. Este percentual será aplicado ao preço da embalagem vigente no momento da venda. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial vinculada a este preço. | OPERACIONAL | — |
| CODAUXILIARMP | NUMBER(20,0) | Código auxiliar da embalagem escolhida para esta matéria prima | OPERACIONAL | — |
| POFERTA | NUMBER(22,6) | Preço de oferta varejo | OPERACIONAL | — |
| POFERTAATAC | NUMBER(22,6) | Preço de oferta atacado | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
