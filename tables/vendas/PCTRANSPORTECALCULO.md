# 📊 Tabela: PCTRANSPORTECALCULO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCALCULO | NUMBER(10,0) | Código do cálculo | CHAVE PRIMÁRIA (PK) | — |
| CODTRANSPORTADORA | NUMBER(6,0) | Código da transportadora | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODTIPOVEICULO | VARCHAR2(15) | Código do típo do veículo | OPERACIONAL | — |
| CODPRACAORIGEM | NUMBER(6,0) | Código da praça de origem | CHAVE ESTRANGEIRA (FK) | [PCPRACA](../core/PCPRACA.md) |
| CODPRACADESTINO | NUMBER(6,0) | Código da praça de destino | CHAVE ESTRANGEIRA (FK) | [PCPRACA](../core/PCPRACA.md) |
| TIPOFAIXA | VARCHAR2(10) | Tipo de faixa de frete | OPERACIONAL | — |
| VLFRETE | NUMBER(22,6) | Valor do frete | OPERACIONAL | — |
| FORMULA | VARCHAR2(200) | Formula utilizada para o calculo do valor do frete | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(8,0) | Código do usuário que excluiu | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que gerou o registro | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fical | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Número do carregamento | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
