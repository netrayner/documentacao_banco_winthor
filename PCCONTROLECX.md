# 📊 Tabela: PCCONTROLECX

> **Descrição (Oracle):** Tabela para controle de abertura e fechamento de caixa.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBANCO | NUMBER(4,0) | Campo para armazenar o número do caixa. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCAIXA | NUMBER(8,0) | Campo para armazenar o código do funcionário responsável pelo caixa. | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURA | DATE | Campo para armazenar a data e hora de abertura do caixa. | CHAVE PRIMÁRIA (PK) | — |
| DTFECHAMENTO | DATE | Campo para armazenar a data e hora de fechamento do caixa. | OPERACIONAL | — |
| DTLIMITEFECHAMENTO | DATE | Campo para armazenar a data e hora limite para fechamento do caixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
