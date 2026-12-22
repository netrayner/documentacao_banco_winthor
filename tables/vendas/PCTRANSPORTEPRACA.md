# 📊 Tabela: PCTRANSPORTEPRACA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRANSPORTE | NUMBER(6,0) | Código do lançamento | CHAVE PRIMÁRIA (PK) | [PCTRANSPORTE](PCTRANSPORTE.md) |
| CODPRACAORIGEM | NUMBER(6,0) | Código praça de origem | CHAVE PRIMÁRIA (PK) | [PCPRACA](../core/PCPRACA.md) |
| CODPRACADESTINO | NUMBER(6,0) | Código praça de destino | CHAVE PRIMÁRIA (PK) | [PCPRACA](../core/PCPRACA.md) |
| CODTIPOVEICULO | NUMBER(6,0) | Tipo de veículo | CHAVE PRIMÁRIA (PK) | — |
| TIPOFAIXA | VARCHAR2(1) | Tipo da praça | CHAVE PRIMÁRIA (PK) | — |
| VLINICIO | NUMBER(22,6) | Valor início | CHAVE PRIMÁRIA (PK) | — |
| VLFINAL | NUMBER(22,6) | Valor final | CHAVE PRIMÁRIA (PK) | — |
| VLMINIMO | NUMBER(22,6) | Valor mínimo | OPERACIONAL | — |
| TIPOFATOR | VARCHAR2(1) | Tipo do fator | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(22,6) | Valor do pedágio | OPERACIONAL | — |
| FATOR | NUMBER(22,6) | Valor/pecentual fator | OPERACIONAL | — |
| PERCGRIS | NUMBER(22,6) | Percentual GRIS | OPERACIONAL | — |
| PERCADV | NUMBER(22,6) | Percentual ADV | OPERACIONAL | — |
| PERCICMS | NUMBER(22,6) | Percentual ICMS | OPERACIONAL | — |
| VLEXCEDENTE | NUMBER(22,6) | Valor excedente | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu o registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
