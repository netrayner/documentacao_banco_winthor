# 📊 Tabela: PCPESSOA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESSOA | NUMBER(8,0) | Chave primária da tabela pccpessoa. | CHAVE PRIMÁRIA (PK) | — |
| CODCLIENTE | NUMBER(8,0) | Chave secundária da tabela pcclient. | CHAVE ESTRANGEIRA (FK) | [PCCLIENT](../core/PCCLIENT.md) |
| CODFORNECEDOR | NUMBER(8,0) | Chave secundária da tabela pcfornec. | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODFUNCIONARIO | NUMBER(8,0) | Chave secundária da tabela pcempr. | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| ECLIENTE | VARCHAR2(1) | Se é cliente. | OPERACIONAL | — |
| EFORNECEDOR | VARCHAR2(1) | Se é fornecedor. | OPERACIONAL | — |
| ETRANSPORTADORA | VARCHAR2(1) | Se é Transportadora. | OPERACIONAL | — |
| EFUNCIONARIO | VARCHAR2(1) | Se é Funcionairo. | OPERACIONAL | — |
| CODFUNCADASTRO | NUMBER(6,0) | Código funcionario que cadastrou. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro. | OPERACIONAL | — |
| CODFUNEXCLUSAO | NUMBER(8,0) | Código funcionario que excluiu. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina. | OPERACIONAL | — |
| CNPJCPF | VARCHAR2(18) | Cnpj ou Cpf. | OPERACIONAL | — |
| NOME | VARCHAR2(40) | Nome pessoa. | OPERACIONAL | — |
| FANTASIA | VARCHAR2(40) | Nome Fantasia. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação. | OPERACIONAL | — |
| ESERVICO | VARCHAR2(1) | Se o fornecedor for prestador de serviço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
