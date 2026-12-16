# 📊 Tabela: PCINTEGRACAOCONTRATODIGITAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(20,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| INFORMACOES | CLOB | Informações referentes ao contrato, preferencialmente criptografadas para evitar modificações | OPERACIONAL | — |
| DATACRIACAO | DATE | Data de criação do registro no banco | OPERACIONAL | — |
| CONTEUDO | BLOB | Conteúdo do contrato | OPERACIONAL | — |
| PRODUTO | VARCHAR2(100) | Aplicação referente ao contrato | OPERACIONAL | — |
| VERSAO | VARCHAR2(30) | Versão do contrato | OPERACIONAL | — |
| ACEITE | VARCHAR2(100) | Aceite do contrato, preferencialmente criptografado | OPERACIONAL | — |
| DATAACEITE | VARCHAR2(100) | Data do aceite do contrato, preferencialmente criptografado | OPERACIONAL | — |
| USUARIOACEITE | VARCHAR2(100) | Matricula do usuário do WinThor que aceitou o contrato, preferencialmente criptografado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
