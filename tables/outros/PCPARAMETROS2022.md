# 📊 Tabela: PCPARAMETROS2022

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTINICIOALTPTABELA | DATE | Data Inicio de intervalo de alteração de preço | OPERACIONAL | — |
| DTFIMALTPTABELA | DATE | Data Fim do periodo de atualização do PTABELA | OPERACIONAL | — |
| SOMENTE_PTABELA_DIF_PVENDA | VARCHAR2(1) | Flag para informar se será feito apenas a atualização dos campos PTABELA <> PVENDA | OPERACIONAL | — |
| SO_DTALTPTABELA_DIF_DTALTPVEND | VARCHAR2(1) | Flag para informar se será feito apenas a atualização dos campos DTALTPTABELA <> DTALTPVENDA | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| ATUALIZADO | VARCHAR2(1) | Flag para indicar se opção foi atualizada | OPERACIONAL | — |
| CODIGOATUALIZACAO | NUMBER(9,0) | Codigo sequencial para controle de chave da tabela. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
