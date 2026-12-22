# 📊 Tabela: PCBENEFIC

> **Descrição (Oracle):** Tabela para armazenar informações do pedido de beneficiamento de produtos.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTFAT | DATE | Indica a data e hora do Faturamento do Pedido de Beneficiamento. | OPERACIONAL | — |
| CODFUNCFAT | NUMBER(8,0) | Matrícula do Funcionário responsável pelo Faturamento do Pedido de Beneficiamento. | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Campo para armazenar o prazo de pagamento para geração do contas a pagar na entrade de beneficiamento | OPERACIONAL | — |
| CODFILIALTRANSF | VARCHAR2(2) | Filial para transferência do estoque do produto de origem. | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(2) | Tipo de lançamento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status Aberto ou Fechado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
