# 📊 Tabela: PCBANCOMOEDA

> **Descrição (Oracle):** Tabela para ligação entre os bancos, moedas e contas contábeis.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBANCO | NUMBER(4,0) | Indica o código do banco. | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Indica o código da moeda. | OPERACIONAL | — |
| CODCONTACONTABIL | VARCHAR2(12) | Indica o código contábil. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código do Plano de Contas. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
