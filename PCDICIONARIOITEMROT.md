# 📊 Tabela: PCDICIONARIOITEMROT

> **Descrição (Oracle):** Campos do dicionário de dados por rotinas - Padrão PC Sistemas

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(4,0) | Código da rotina | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | Nome do campo | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETO | VARCHAR2(100) | Nome da tabela | CHAVE PRIMÁRIA (PK) | — |
| EDITAVEL | CHAR(1) | Campo editável | OPERACIONAL | — |
| ORDEMCAD | NUMBER | Ordenação no cadastro | OPERACIONAL | — |
| ORDEMPSQ | NUMBER | Ordenação na pesquisa | OPERACIONAL | — |
| PSQAUXILIAR | VARCHAR2(100) | Pesquisa: campo de verificação para complementar a pesquisa de registro | OPERACIONAL | — |
| PSQCAMPO | VARCHAR2(200) | Pesquisa: Campo a serem exibidos na grid de pesquisa | OPERACIONAL | — |
| PSQFILTRO | VARCHAR2(200) | Pesquisa: Filtros aplicados na pesquisa, fixo. | OPERACIONAL | — |
| PSQRETORNODESCRICAO | VARCHAR2(200) | Pesquisa: Descrição que será retornada | OPERACIONAL | — |
| PSQOBJETO | VARCHAR2(100) | Pesquisa: Tabela base da pesquisa | OPERACIONAL | — |
| SECAO | VARCHAR2(200) | Seção ou agrupador de campo | OPERACIONAL | — |
| VALORDEFAULT | VARCHAR2(30) | Valor default do campo | OPERACIONAL | — |
| USARNAPESQUISA | CHAR(1) | Campo vísivel na pesquisa | OPERACIONAL | — |
| EXIBIRRESPESQ | CHAR(1) | Campo vísivel no resultado da pesquisa | OPERACIONAL | — |
| CODROTINACAD | NUMBER(4,0) | Código da rotina utilizada para cadastrar este campo | OPERACIONAL | — |
| GERALOG | CHAR(1) | Se o campo gera log ou não | OPERACIONAL | — |
| PSQRETORNOCODIGO | VARCHAR2(200) | Pesquisa: Código que será retornado na pesquisa | OPERACIONAL | — |
| CODCONTROLE_EDITAVEL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| OBRIGATORIO | VARCHAR2(100) | Campo obrigatório | OPERACIONAL | — |
| VISIVEL | VARCHAR2(100) | Campo vísivel no cadastro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| EXECUTAACAO | NUMBER(2,0) | Executação a ação parametrizada para este campo. | OPERACIONAL | — |
| PSQFILTRO131 | VARCHAR2(500) | CONTEM SCRIPT DE ACESSO A DADOS DA ROTINA 132 | OPERACIONAL | — |
| UTILIZACADASTRODINAMICO | VARCHAR2(1) | Define se utiliza o cadastro dinâmico ou a rotina de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
