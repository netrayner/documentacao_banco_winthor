# 📊 Tabela: PCINTEGRACAOCONTRATOLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(20,0) | Chave primária da tabela | OPERACIONAL | — |
| INFORMACOES | CLOB | Informações referentes ao contrato, preferencialmente criptografadas para evitar modificações | OPERACIONAL | — |
| DATACRIACAO | DATE | Data de criação do registro no banco | OPERACIONAL | — |
| CONTEUDO | BLOB | Conteúdo do contrato | OPERACIONAL | — |
| PRODUTO | VARCHAR2(100) | Aplicação referente ao contrato | OPERACIONAL | — |
| VERSAO | VARCHAR2(30) | Versão do contrato | OPERACIONAL | — |
| ACEITE | VARCHAR2(100) | Aceite do contrato, preferencialmente criptografado | OPERACIONAL | — |
| DATAACEITE | VARCHAR2(100) | Data do aceite do contrato, preferencialmente criptografado | OPERACIONAL | — |
| USUARIOACEITE | VARCHAR2(100) | Matricula do usuário do WinThor que aceitou o contrato, preferencialmente criptografado | OPERACIONAL | — |
| DATAMOV | DATE | Data da alteração do registro | OPERACIONAL | — |
| USUARIOMOV | VARCHAR2(50) | Usuário do banco que executou a alteração na tabela principal | OPERACIONAL | — |
| CAMPOMOV | CLOB | Campo da tabela principal que sofreu alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
