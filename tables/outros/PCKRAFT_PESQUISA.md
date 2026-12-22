# 📊 Tabela: PCKRAFT_PESQUISA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de geração do registro. | CHAVE PRIMÁRIA (PK) | — |
| MODELEZ | VARCHAR2(1) | Possui modelez. | OPERACIONAL | — |
| MODELEZMEIOMETRO | VARCHAR2(1) | Possui modelez a 1,5 metro do balcão. | OPERACIONAL | — |
| MIXOBRIGATORIO | VARCHAR2(1) | Possui mix obrigatorio. | OPERACIONAL | — |
| PROMOCAO | VARCHAR2(1) | Possui promoção. | OPERACIONAL | — |
| OBSPROMOCAO | VARCHAR2(40) | Observação sobre a promoção. | OPERACIONAL | — |
| PLANOGRAMA | VARCHAR2(1) | Possui planograma. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
