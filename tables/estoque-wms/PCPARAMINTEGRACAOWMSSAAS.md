# 📊 Tabela: PCPARAMINTEGRACAOWMSSAAS

> **Descrição (Oracle):** Tabela para armazenar parametros de integração do WMS SaaS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PARAMETRO | VARCHAR2(100) | Indica o nome do parâmetro. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(400) | Indica o valor do parâmetro. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | CÓDIGO DA FILIAL | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(400) | Indica a descrição do parâmetro | OPERACIONAL | — |
| TIPO | VARCHAR2(100) | Indica o tipo do parâmetro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
