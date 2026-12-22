# 📊 Tabela: PCRELCAMPOSSEL

> **Descrição (Oracle):** Gerador de relatório fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELATORIO | NUMBER(4,0) | Código do relatório | OPERACIONAL | — |
| CODCAMPO | NUMBER(6,0) | Código do campo | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | Nome do campo da tabela | OPERACIONAL | — |
| FUNCAO | VARCHAR2(5) | Função de agrupamento dos campos | OPERACIONAL | — |
| ORDEM | NUMBER(4,0) | Ordem dos campos que irão sair no relatorio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
