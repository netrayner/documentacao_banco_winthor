# 📊 Tabela: PCLOGCADASTRO

> **Descrição (Oracle):** Log gerado na rotina de cadastro que utiliza o dicionário de dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| VERSAOAPLICATIVO | VARCHAR2(15) | Versão do aplicativo utilizado na ação | OPERACIONAL | — |
| ESTACAO | VARCHAR2(50) | Estação utilizada na ação | OPERACIONAL | — |
| USUARIOREDE | VARCHAR2(50) | Nome do usuário de rede logado | OPERACIONAL | — |
| NOMEOBJETO | VARCHAR2(130) | Tabela do registros modificado | OPERACIONAL | — |
| ACAO | CHAR(1) | Ação realizada: A - Alteração, X - Exclusão | OPERACIONAL | — |
| ROWIDCAMPO | VARCHAR2(30) | Rowid do registro alterado | OPERACIONAL | — |
| VALOROLD | CLOB | Valor anterior a ação realizada | OPERACIONAL | — |
| MATRICULAUSUARIO | NUMBER(22,0) | Matricula do usuário responsável pela ação | OPERACIONAL | — |
| NOMEAPLICACAO | VARCHAR2(30) | Rotina utilizada na ação | OPERACIONAL | — |
| DATALOG | DATE | Data de geração do Log | OPERACIONAL | — |
| CODROTINA | NUMBER(22,0) | Código da rotina | OPERACIONAL | — |
| VALORNEW | CLOB | Valor atual da alteração no cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
