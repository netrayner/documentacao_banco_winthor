# 📊 Tabela: PCCONTATOFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOCONTATO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CGCCPF | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| DTNASCIMENTO | DATE | Sem descrição | OPERACIONAL | — |
| HOBBIE | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| TIME | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| NOMECONJUGE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTNASCCONJUGE | DATE | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CIDADE | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TELEFONE | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CELULAR | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Grava Data e Hora da Última Importação. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
