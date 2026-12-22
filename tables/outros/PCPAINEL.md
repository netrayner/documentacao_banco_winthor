# 📊 Tabela: PCPAINEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO_PORTAL | VARCHAR2(45) | Código Portal. | CHAVE PRIMÁRIA (PK) | [PCPORTAL](PCPORTAL.md) |
| CODIGO_PAINEL | VARCHAR2(45) | Código do Painel. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula. | CHAVE PRIMÁRIA (PK) | [PCPORTAL](PCPORTAL.md) |
| ID_WIDGET | NUMBER | Id_widget. | CHAVE PRIMÁRIA (PK) | [PCWIDGET](PCWIDGET.md) |

---
*Documentação gerada automaticamente.*
