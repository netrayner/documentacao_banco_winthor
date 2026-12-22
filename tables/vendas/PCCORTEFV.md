# 📊 Tabela: PCCORTEFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido do palm | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido do Winthor | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do rca | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Data do pedido no palm | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código de barras | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sequencia | OPERACIONAL | — |
| QTANT | NUMBER(20,6) | Quantidade anterior ao corte | OPERACIONAL | — |
| QTCORTE | NUMBER(20,6) | Quantidade cortada | OPERACIONAL | — |
| DTCORTE | DATE | Data do corte | OPERACIONAL | — |
| CODFUNCCORTE | VARCHAR2(80) | Código do Usuario que fez o corte | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Código da rotina onde foi feito o corte | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Máquina onde foi feito o corte | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial do pedido | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da Filial retira do item | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
