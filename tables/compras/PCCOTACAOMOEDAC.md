# 📊 Tabela: PCCOTACAOMOEDAC

> **Descrição (Oracle):** Tabela de Moedas Estrangeiras.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| MOEDA | VARCHAR2(40) | Moeda | OPERACIONAL | — |
| PAIS | VARCHAR2(40) | Pais | OPERACIONAL | — |
| SIMBOLO | VARCHAR2(10) | Símbolo da moeda. Ex.: US$. | OPERACIONAL | — |
| CODSISCOMEX | NUMBER(10,0) | Código SISCOMEX da Moeda. | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do Pais | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da Exclusão | OPERACIONAL | — |
| TIPOCONVERSAO | VARCHAR2(1) | Tipo de Conversão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
