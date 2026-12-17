# 📊 Tabela: PCPARAMROTULOITEM

> **Descrição (Oracle):** Tabela de paramêtro item rótulo.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(40) | Identificador do rótulo obtido da tabela PCPARAMROTULO. | CHAVE PRIMÁRIA (PK) | [PCPARAMROTULO](PCPARAMROTULO.md) |
| DESCRICAO | VARCHAR2(255) | Descrição do valor do rótulo a apresentar na tela. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(15) | Valor do rótulo a gravar na tabela PCPARAMFILIAL. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
