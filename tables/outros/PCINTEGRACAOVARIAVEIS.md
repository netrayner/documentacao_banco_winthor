# 📊 Tabela: PCINTEGRACAOVARIAVEIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| CHAVE | VARCHAR2(40) | Chave cadastrada nos layouts de comunicação e transformação | OPERACIONAL | — |
| TIPOCHAVE | VARCHAR2(20) | Armazena a parte do layout que a chave foi criada. Ex: (BODY, HEADER) | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(20) | Armazena o tipo de valor referente a chave. EX: (string, integer, select) | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Chave extrangeira para a tabela de rota serviço | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| DTULTALTER | DATE | Data de última alteração | OPERACIONAL | — |
| CODEMPALTER | VARCHAR2(40) | Código emp alteração | OPERACIONAL | — |
| VALOR | CLOB | Armazena o valor referente a chave | OPERACIONAL | — |
| PARAMSISTEMA | VARCHAR2(1) | N para Parâmetros de Usuário e S para Parâmetros de Sistema. | OPERACIONAL | — |
| VISIVELWIZARD | VARCHAR2(1) | Informa se parametro esta visivel no Wizard. ex: S ou N\t | OPERACIONAL | — |
| ORDENACAOWIZARD | NUMBER(10,0) | Ordem do Parametro no Wizard | OPERACIONAL | — |
| DESCRICAOPARAM | VARCHAR2(150) | Breve descricao do Parametro | OPERACIONAL | — |
| IDEMPRESAFILIAL | NUMBER(10,0) | Id da empresa filial da variável. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
