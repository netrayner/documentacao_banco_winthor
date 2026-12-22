# 📊 Tabela: PCBENEFICORIGEM

> **Descrição (Oracle):** Criar tabela para armazenar itens do pedido de beneficiamento, referente aos produtos de remessa.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTENTREGUE | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(8,4) | Contém o valor do percentual de IPI informado para o produto de origem. | OPERACIONAL | — |
| PERCICM | NUMBER(8,4) | Contém o valor do percentual de ICMS informado para o produto de origem. | OPERACIONAL | — |
| ST | NUMBER(12,6) | Contém o valor do ST informado para o produto de origem. | OPERACIONAL | — |
| BASEICST | NUMBER(12,6) | Contém o valor da base do ST informado para o produto de origem. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Contém a situação tributária informada para o produto de origem. | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Indica o código fiscal. | OPERACIONAL | — |
| QTPERDA | NUMBER(14,8) | Quantidade perda de insumos. | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do Motivo da Desoneração do ICMS | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS Desonerado | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
