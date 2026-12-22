# 📊 Tabela: PCTABESCRSPED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Sequência da tabela | CHAVE PRIMÁRIA (PK) | — |
| TABELA | VARCHAR2(20) | Número da tabela no SPED | OPERACIONAL | — |
| DATAINIESCR | DATE | Data Inicial da Escrituração conforme leiaute SPED | OPERACIONAL | — |
| DATAFINESCR | DATE | Data Final da Escrituração conforme leiaute SPED | OPERACIONAL | — |
| CODNATREC | VARCHAR2(3) | Código da Natureza da Receita da tabela no SPED | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| DESCRPRODUTO | VARCHAR2(1000) | Descrição do Produto | OPERACIONAL | — |
| NCM | VARCHAR2(20) | NCM - Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(50) | Descrição da embalagem | OPERACIONAL | — |
| VOLUME | VARCHAR2(100) | Descrição do volume | OPERACIONAL | — |
| VOLUMEINICIAL | NUMBER(18,6) | Valor numérico do Volume inicial | OPERACIONAL | — |
| VOLUMEFINAL | NUMBER(18,6) | Valor numérico do Volume final | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(5) | Tipo do Registro para ser filtrado caso necessário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
