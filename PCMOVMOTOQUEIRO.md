# 📊 Tabela: PCMOVMOTOQUEIRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODMOTOQUEIRO | NUMBER(10,0) | Código do motoqueiro | CHAVE PRIMÁRIA (PK) | — |
| CODVEICULO | NUMBER(10,0) | Código do veículo | OPERACIONAL | — |
| CODTRANSPORTADORA | NUMBER(10,0) | Cód. Transportadora | CHAVE PRIMÁRIA (PK) | — |
| CODBAIRROORIGEM | NUMBER(10,0) | Bairro origem | OPERACIONAL | — |
| CODBAIRRODESTINO | NUMBER(10,0) | Bairro destino | OPERACIONAL | — |
| VLTAXAENTREGA | NUMBER(18,6) | Valor da taxa de entrega | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saida do motoqueiro | OPERACIONAL | — |
| KMINICIAL | NUMBER(18,6) | Kilometragem inicial | OPERACIONAL | — |
| HISTORICOSAIDA | VARCHAR2(300) | Historico de saida | OPERACIONAL | — |
| DTRETORNO | DATE | Data de retorno | OPERACIONAL | — |
| KMFINAL | NUMBER(18,6) | Kilometragem final | OPERACIONAL | — |
| HISTORICORETORNO | VARCHAR2(300) | Historico de retorno | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial do pedido | OPERACIONAL | — |
| PERCPARTICIPACAO | NUMBER(18,6) | % Participação da empresa no frete | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
