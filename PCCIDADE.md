# 📊 Tabela: PCCIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCIDADE | NUMBER(6,0) | codcidade ¿ Ajuda para o campo | CHAVE PRIMÁRIA (PK) | — |
| NOMECIDADE | VARCHAR2(80) | Nome | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código do IBGE | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| POPULACAO | NUMBER(8,0) | Indica o numero de habitantes da cidade. | OPERACIONAL | — |
| CODMUNESTADUAL | NUMBER(8,0) | Indica o código do município no estado. | OPERACIONAL | — |
| UTILIZAFRETETRANSP | VARCHAR2(1) | Identifica se irá utilizar o o processo de frete de transportadora para a cidade | OPERACIONAL | — |
| CODMUNSIAFI | NUMBER(10,0) | Código Municipio SIAFI | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude geografica da cidade | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude geografica da cidade | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
