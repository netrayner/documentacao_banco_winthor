# 📊 Tabela: PCVLFRETEAUTONOMOPESOKM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FAIXAINICIAL | NUMBER(12,4) | Faixa Inicial | OPERACIONAL | — |
| FAIXAFINAL | NUMBER(12,4) | Faixa Final | OPERACIONAL | — |
| VALORREFERENCIA | NUMBER(12,4) | Valor Referência | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Código da Filial | CHAVE ESTRANGEIRA (FK) | [PCTRIBOUTROS](../outros/PCTRIBOUTROS.md) |
| UFDESTINO | VARCHAR2(2) | UF Destino | CHAVE ESTRANGEIRA (FK) | [PCTRIBOUTROS](../outros/PCTRIBOUTROS.md) |

---
*Documentação gerada automaticamente.*
