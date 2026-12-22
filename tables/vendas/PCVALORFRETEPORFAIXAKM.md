# 📊 Tabela: PCVALORFRETEPORFAIXAKM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FAIXAINICIAL | NUMBER(8,4) | Faixa Inicial | OPERACIONAL | — |
| FAIXAFINAL | NUMBER(8,4) | Faixa Final | OPERACIONAL | — |
| VALORREFERENCIA | NUMBER(8,4) | Valor Referência | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial | CHAVE ESTRANGEIRA (FK) | [PCTRIBOUTROS](../outros/PCTRIBOUTROS.md) |
| UFDESTINO | VARCHAR2(2) | UF Destino | CHAVE ESTRANGEIRA (FK) | [PCTRIBOUTROS](../outros/PCTRIBOUTROS.md) |

---
*Documentação gerada automaticamente.*
