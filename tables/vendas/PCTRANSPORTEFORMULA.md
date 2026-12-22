# 📊 Tabela: PCTRANSPORTEFORMULA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRANSPORTADORA | NUMBER(6,0) | Código da transportadora cadastrado na rotina 202 - Fornecedor | CHAVE PRIMÁRIA (PK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODPRACAORIGEM | NUMBER(6,0) | Código praça de origem | CHAVE PRIMÁRIA (PK) | [PCPRACA](../core/PCPRACA.md) |
| CODPRACADESTINO | NUMBER(6,0) | Código praça de destino | CHAVE PRIMÁRIA (PK) | [PCPRACA](../core/PCPRACA.md) |
| CODTIPOVEICULO | NUMBER(6,0) | Tipo de veículo | CHAVE PRIMÁRIA (PK) | — |
| TIPOFAIXA | VARCHAR2(1) | Tipo da praça | CHAVE PRIMÁRIA (PK) | — |
| FORMULA | VARCHAR2(1000) | Cadastro da formula | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu o registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário de alteração | OPERACIONAL | — |
| CODTRANSPORTE | NUMBER(6,0) | Código da figura de transporte PCTRANSPORTE | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
