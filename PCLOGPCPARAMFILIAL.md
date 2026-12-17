# 📊 Tabela: PCLOGPCPARAMFILIAL

> **Descrição (Oracle):** Tabela de log da PCPARAMFILIAL.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTALTER | DATE | Data da alteração do parametro. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(8,0) | Código do funcionario da alteração. | CHAVE PRIMÁRIA (PK) | — |
| NOMEPARAM | VARCHAR2(34) | Nome do parametro. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| VALORATUAL | VARCHAR2(1000) | Valor pararametro atual. | OPERACIONAL | — |
| VALORANTIGO | VARCHAR2(1000) | Valor pararametro antigo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
