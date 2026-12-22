# 📊 Tabela: PCLOGREPOSICAOVAREJOMED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial Origem | CHAVE PRIMÁRIA (PK) | — |
| CODFILIALDESTINO | VARCHAR2(2) | Código da Filial Destino | CHAVE PRIMÁRIA (PK) | — |
| DATAPROCAGENDA | DATE | Data de Processamento | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCGER | NUMBER(8,0) | Matrícula da execução\t | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(240) | Mensagem de Logx | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
