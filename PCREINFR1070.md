# 📊 Tabela: PCREINFR1070

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Identificador do grupo | OPERACIONAL | — |
| TIPOPROCESSO | CHAR(1) | Tipo do processo | OPERACIONAL | — |
| NUMPROCESSO | VARCHAR2(20) | Número do processo | OPERACIONAL | — |
| INIVALID | VARCHAR2(7) | Inicio de validade | OPERACIONAL | — |
| FIMVALID | VARCHAR2(7) | Final da validade | OPERACIONAL | — |
| CODVARA | VARCHAR2(10) | Código da vara | OPERACIONAL | — |
| UFSECAO | CHAR(2) | Unidade federativa da seção | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade | CHAVE ESTRANGEIRA (FK) | [PCCIDADE](PCCIDADE.md) |
| AUTORIAACAOJUDICIAL | CHAR(1) | Autoria da ação judicial | OPERACIONAL | — |
| INIVALID_PK | VARCHAR2(7) | Inicio de validade PK | OPERACIONAL | — |
| FIMVALID_PK | VARCHAR2(7) | Final da validade PK | OPERACIONAL | — |
| DTSOLICITACAOEXCLUSAO | DATE | Data de solicitação de exclusão | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário de alteração | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
