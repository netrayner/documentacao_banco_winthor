# 📊 Tabela: PCLOGREMCNAB

> **Descrição (Oracle):** Tabela para gravação de log de arquivos magnéticos gerados pelas rotinas do módulo 15

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(10,0) | Chave primária da tabela, numero sequencial | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial selecionada na geração do arquivo | OPERACIONAL | — |
| DTGERACAO | DATE | Data que o arquivo foi gerado na rotina | OPERACIONAL | — |
| NOMEARQUIVO | VARCHAR2(80) | Nome do arquivo gerado pelo usuário | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuário que gerou o arquivo | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Nome do usuário que gero o arquivo | OPERACIONAL | — |
| ROTINA | VARCHAR2(80) | Nome da rotina que gero o arquivo | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Márquina que gerou o arquivo de remessa | OPERACIONAL | — |
| TIPOREMESSA | VARCHAR2(20) | Se o arquivo é de remessa ou de abatimento ou alteração de registro | OPERACIONAL | — |
| CODBANCOCM | NUMBER(4,0) | Gravar o código do banco utilizado na geração da remessa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
