# 📊 Tabela: PCGMPREMIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do prêmio | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | Código da parametrização do prêmio | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](../vendas/PCGMPARAMMETA.md) |
| GRATIFICACAO | VARCHAR2(1) | Tipo de gratificação: ''V'' VALOR,''P'' PONTO,''G'' %FATURAMENTO GERAL,''F'' %FATURAMENTO CRITÉRIO, ''I'' INADIMPLÊNCIA ,''R'' RECEBIMENTO | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Data da exclusão do prêmio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
