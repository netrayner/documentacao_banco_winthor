# 📊 Tabela: PCMANIFPROD

> **Descrição (Oracle):** Tabela para seleção de produto de uma Manifestação, incluídos na rotina 1902.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMANIF | NUMBER(8,0) | Código de produto incluido em uma Manifestação. | OPERACIONAL | — |
| NUMSEQ | NUMBER(2,0) | Número da Manifestação à qual a seleção de produtos pertence. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Número de sequencia da Manifestação. | OPERACIONAL | — |
| QTRECLAMADA | NUMBER(20,6) | Indica a quantidade reclamada/avaria informada pelo cliente. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da Nota | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do Motorista | OPERACIONAL | — |
| CODRCA | NUMBER(4,0) | Código do Rca | OPERACIONAL | — |
| CODTRANSPORTADOR | NUMBER(6,0) | Código do Transportador | OPERACIONAL | — |
| CODAJUDANTE | NUMBER(8,0) | Identifica o ajudate do motorista | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
