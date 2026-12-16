# 📊 Tabela: PCPROMI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Descricao coluna QT | CHAVE PRIMÁRIA (PK) | — |
| VLVENDAMIN | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVENDAMAX | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| QTMAXVENDA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTMAXDIA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CODPROPRINC | NUMBER(6,0) | Código da campanha principal. Permite agrupar varias campanhas a uma só. | OPERACIONAL | — |
| RESTRICAOVALORMIN | NUMBER(18,6) | Restrição valor mínimo | OPERACIONAL | — |
| RESTRICAOQTMIN | NUMBER(6,0) | Quantidade mínima. | OPERACIONAL | — |
| RESTRICAOGRUPO | VARCHAR2(1) | Restrição ao grupo. | OPERACIONAL | — |
| PRODOBRIG | VARCHAR2(1) | Produto Obrigatório. | OPERACIONAL | — |
| QTLIMITEBRINDE | NUMBER(6,2) | Campo para armazenar a quantidade limite para o brinde, com o objetivo de servir como limitador adicional para término de campanhas | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código Auxiliar Embalagem | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Coluna de identifição de alteração para integracao com PDV Supermercados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
