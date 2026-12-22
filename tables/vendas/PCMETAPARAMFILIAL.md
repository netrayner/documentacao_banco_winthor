# 📊 Tabela: PCMETAPARAMFILIAL

> **Descrição (Oracle):** Tabela de parâmetro por filial.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(4,0) | Informar max(id) neste campo. Identificadores do parametro: ID e NOME. | OPERACIONAL | — |
| NOME | VARCHAR2(34) | Nome do parâmetro. | CHAVE PRIMÁRIA (PK) | — |
| TITULO | VARCHAR2(300) | Título do parâmetro. | OPERACIONAL | — |
| PORFILIAL | CHAR(1) | Por filial. | OPERACIONAL | — |
| TEXTOAJUDA | VARCHAR2(2000) | Texto da ajuda. | OPERACIONAL | — |
| TIPODADOS | CHAR(1) | Tipo de dados (Número, Data, Hora, Timestamp (data e hora), Alfanumérico, Boolean). | OPERACIONAL | — |
| TAMDADOS | NUMBER(4,0) | Tamanho para o tipo de dados. | OPERACIONAL | — |
| ESCALADADOS | NUMBER(4,0) | Quantidade de casas decimais após a vírgula para o parâmetro do tipo numérico. | OPERACIONAL | — |
| VALORTRUE | VARCHAR2(1000) | Valor do campo que representa "True" caso o tipo de dados seja boolean. | OPERACIONAL | — |
| VALORFALSE | VARCHAR2(1000) | Valor do campo que representa "False" caso o tipo de dados seja boolean. | OPERACIONAL | — |
| ASSUNTOS | VARCHAR2(50) | Lista de IDs de assuntos separados por vírgula e sem espaços. | OPERACIONAL | — |
| ORIGEM | VARCHAR2(2) | Informar NULL. Para os parâmetros antigos, importados de outras tabelas, foram usados "CO" = gravar também na PCCONSUM, "FI" = gravar também na PCFILIAL. | OPERACIONAL | — |
| EDITAVEL | CHAR(1) | "S"=parâmetro editável pelo usuário, "N"=parâmetro alterado por uma rotina, e não pelo usuário. | OPERACIONAL | — |
| PESQUISATABELA | VARCHAR2(100) | Nome da tabela usada na janela de pesquisa. | OPERACIONAL | — |
| PESQUISACAMPOS | VARCHAR2(200) | Nome dos campos usados na janela de pesquisa. | OPERACIONAL | — |
| PESQUISACAMPOCODIGO | VARCHAR2(30) | Nome do campo "Código" na janela de pesquisa. | OPERACIONAL | — |
| PESQUISACAMPODESCRICAO | VARCHAR2(30) | Nome do campo "Descrição" na janela de pesquisa. | OPERACIONAL | — |
| PESQUISAPARAMNOWHERE | VARCHAR2(30) | Nome do parâmetro a acrescentar na cláusula Where da instrução SQL usada na janela de pesquisa. | OPERACIONAL | — |
| PESQUISASQLADICIONAL | VARCHAR2(200) | Instrução SQL a acrescentar na SQL usada na janela de pesquisa. | OPERACIONAL | — |
| PESQUISACODROTINACADASTRO | NUMBER(4,0) | Código da rotina de cadastro do WinThor que poderá ser chamada da janela de pesquisa. | OPERACIONAL | — |
| CODROTULO | VARCHAR2(40) | Código da tabela de rótulos. | CHAVE ESTRANGEIRA (FK) | [PCPARAMROTULO](../outros/PCPARAMROTULO.md) |
| VALORDEFAULT | VARCHAR2(1000) | Valor padrão para o parâmetro. | OPERACIONAL | — |
| IDNAFILIAL | NUMBER(4,0) | Código do parâmetro correspondente na filial. | OPERACIONAL | — |
| IDPARAMPAI | NUMBER(4,0) | Id do parâmetro que este parâmetro ficará abaixo. | OPERACIONAL | — |
| DTALTER | DATE | Data da última alteração do registro. Usado para decidir se realiza um update ou não. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
