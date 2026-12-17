# 📊 Tabela: PCDICIONARIOITEMROTCUST

> **Descrição (Oracle):** Campos do dicionário de dados por rotinas - Customizado pelo cliente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(4,0) | Nome do campo | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | Nome da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETO | VARCHAR2(100) | Campo editável | CHAVE PRIMÁRIA (PK) | — |
| EDITAVEL | CHAR(1) | Campo obrigatório | OPERACIONAL | — |
| OBRIGATORIO | CHAR(1) | Máscara do campo | OPERACIONAL | — |
| MASCARA | VARCHAR2(30) | Ordenação no cadastro | OPERACIONAL | — |
| ORDEMCAD | NUMBER | Ordenação na pesquisa | OPERACIONAL | — |
| ORDEMPSQ | NUMBER | Visível na pesquisa | OPERACIONAL | — |
| USARNAPESQUISA | CHAR(1) | Visível no resultado da pesquisa | OPERACIONAL | — |
| EXIBIRRESPESQ | CHAR(1) | Pesquisa: Campo complementar a pesquisa de registros | OPERACIONAL | — |
| PSQAUXILIAR | VARCHAR2(100) | Pesquisa: Campos que serão exibido no grid da pesquisa | OPERACIONAL | — |
| PSQCAMPO | VARCHAR2(200) | Pesquisa: Filtro fixo da pesquisa | OPERACIONAL | — |
| PSQFILTRO | VARCHAR2(200) | Pesquisa: Descrição de retorno do resultado da pesquisa | OPERACIONAL | — |
| PSQRETORNODESCRICAO | VARCHAR2(200) | Pesquisa: Tabela base da pesquisa | OPERACIONAL | — |
| PSQOBJETO | VARCHAR2(100) | Seção ou agrupador de campos | OPERACIONAL | — |
| SECAO | VARCHAR2(200) | Valor default do registro | OPERACIONAL | — |
| VALORDEFAULT | VARCHAR2(30) | Vísivel no cadastro | OPERACIONAL | — |
| VISIVEL | CHAR(1) | Código da rotina que da manutenção no campo | OPERACIONAL | — |
| CODROTINACAD | NUMBER(4,0) | Se o campo gera ou não log de alteração | OPERACIONAL | — |
| GERALOG | CHAR(1) | Formatação do campo: U: Caixa alta, N: Livre, L: Caixa baixa | OPERACIONAL | — |
| CHARCASE | CHAR(1) | Pesquisa: Código de retorno do resultado da pesquisa | OPERACIONAL | — |
| PSQRETORNOCODIGO | VARCHAR2(200) | Ajuda do campo | OPERACIONAL | — |
| AJUDA | VARCHAR2(255) | Sem descrição | OPERACIONAL | — |
| EXECUTAACAO | NUMBER(2,0) | Executação a ação parametrizada para este campo. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de Cadastro | OPERACIONAL | — |
| CODCONTROLE_EDITAVEL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PSQRETIRACARACTERES | CHAR(1) | Sem descrição | OPERACIONAL | — |
| AUTOGERAR | VARCHAR2(150) | Descricao coluna AUTOGERAR | OPERACIONAL | — |
| CRIPTOGRAFAR | VARCHAR2(1) | Criptografar informação no banco. | OPERACIONAL | — |
| PSQFILTRO131 | VARCHAR2(500) | CONTEM SCRIPT DE ACESSO A DADOS DA ROTINA 133 | OPERACIONAL | — |
| CODROTULO | VARCHAR2(40) | Código do Rótulo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
