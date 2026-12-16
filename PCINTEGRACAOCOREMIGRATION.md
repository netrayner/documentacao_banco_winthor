# 📊 Tabela: PCINTEGRACAOCOREMIGRATION

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(255) | Armazena o nome do migration | OPERACIONAL | — |
| DTCRIACAO | DATE | Armazena a data de criação | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Armazena a data de atualização | OPERACIONAL | — |
| DESCRICAOERRO | CLOB | Armazena a descrição do erro | OPERACIONAL | — |
| SUCESSO | VARCHAR2(1) | Armazena o valor S para caso a integração seja SUCESSO e N para caso haja erro | OPERACIONAL | — |
| TENTATIVAS | NUMBER(10,0) | Quantidade de tentativas | OPERACIONAL | — |
| TESTE | VARCHAR2(1) | Armazena o valor S caso ambiente teste ou N caso contrário | OPERACIONAL | — |
| SQLGERADO | CLOB | Armazena o sql ou bloco anônimo com os inserts ou updates do layout | OPERACIONAL | — |
| VERSAO | VARCHAR2(10) | Versão do layout | OPERACIONAL | — |
| PROJETONOME | VARCHAR2(20) | Nome do layout | OPERACIONAL | — |
| TABELA | VARCHAR2(40) | Nome da tabela do layout | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
