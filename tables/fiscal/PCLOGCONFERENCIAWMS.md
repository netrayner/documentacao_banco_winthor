# 📊 Tabela: PCLOGCONFERENCIAWMS

> **Descrição (Oracle):** Tabela que armazena o LOG das conferências de estoque no WMS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do LOG. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do Carregamento. | OPERACIONAL | — |
| NUMSEQCONF | NUMBER(20,0) | Número sequencial do LOG. | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número da ordem de serviço que está sendo conferida. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto que está sendo conferido. | OPERACIONAL | — |
| QT | NUMBER(20,8) | Quantidade conferida. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Código do funcionário que conferiu a mercadoria. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Número da rotina que gerou o registro na tabela. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
