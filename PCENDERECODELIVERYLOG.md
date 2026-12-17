# 📊 Tabela: PCENDERECODELIVERYLOG

> **Descrição (Oracle):** Tabela para gravação de log da geração do acerto de entrega da rotina 2081 - delivery do autosserviço.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da movimentação. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento/borderô. | OPERACIONAL | — |
| CODFUNCALT | VARCHAR2(100) | Código do usuário da rotina. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
