# 📊 Tabela: PCPREENTDATAVALIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(6,0) | Informação referente ao número do bônus. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Informação referente ao código do produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Informação referente ao número do lote. | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Quantidade de entrada produto incluso no bônus. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do produto contido no bônus. | CHAVE PRIMÁRIA (PK) | — |
| QTAVARIA | NUMBER(20,6) | Quantidade de entrada avariada produto incluso no bônus. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
