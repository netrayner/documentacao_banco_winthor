# 📊 Tabela: PCCONTRATOCAMBIO

> **Descrição (Oracle):** Tabela de Contratos de Câmbio

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | VARCHAR2(20) | Número do contrato de câmbio | CHAVE PRIMÁRIA (PK) | — |
| DTCONTRATO | DATE | Data do contrato de câmbio | OPERACIONAL | — |
| TIPOCONTRATO | NUMBER(3,0) | Tipo do contrato | OPERACIONAL | — |
| CODBANCO | NUMBER(10,0) | Código do banco | CHAVE PRIMÁRIA (PK) | — |
| CODCORRETORA | NUMBER(6,0) | Código da corretora de cãmbio | OPERACIONAL | — |
| MOEDAESTRANGEIRA | NUMBER(6,0) | Código da moeda estrangeira | OPERACIONAL | — |
| TXCAMBIO | NUMBER(18,6) | Taxa de câmbio | OPERACIONAL | — |
| DTPREVLIQUIDACAO | DATE | Data prevista para liquidação | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observações | OPERACIONAL | — |
| DTCANC | DATE | Data de cancelamento do contrato de câmbio | OPERACIONAL | — |
| IBANC | VARCHAR2(20) | Código iBanc da banco destinado para deposito. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor que vai receber o pagamento. | OPERACIONAL | — |
| PRACA | VARCHAR2(20) | Identificação da praça | OPERACIONAL | — |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação no Controle de Embarque | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
