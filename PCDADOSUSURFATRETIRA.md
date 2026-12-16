# 📊 Tabela: PCDADOSUSURFATRETIRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMDOC | NUMBER(10,0) | Número do Documento | CHAVE PRIMÁRIA (PK) | — |
| TIPODOC | VARCHAR2(1) | Tipo do Documento | CHAVE PRIMÁRIA (PK) | — |
| CODIGOFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODVEICULO | NUMBER(10,0) | Código do Veículo | OPERACIONAL | — |
| CODIGOTRANSPORTADORA | NUMBER(10,0) | Código da Transportadora | OPERACIONAL | — |
| CODCONTATRANSF | NUMBER(10,0) | Código da Conta Gerencial de Transferência | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de Cobrança Transferência Retira | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
