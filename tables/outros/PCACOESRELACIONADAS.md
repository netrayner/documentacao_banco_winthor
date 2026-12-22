# 📊 Tabela: PCACOESRELACIONADAS

> **Descrição (Oracle):** Ações relacionado a tabela do dicionário de dados por rotina

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODACAORELACIONADA | NUMBER(4,0) | Código da ação relacionada | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(4,0) | Código da rotina que utiliza esta ação | CHAVE PRIMÁRIA (PK) | — |
| TITULOACAO | VARCHAR2(100) | Título do ação | OPERACIONAL | — |
| INDICE | NUMBER(4,0) | Índice para ordenação de criação da ação | OPERACIONAL | — |
| ATIVO | CHAR(1) | Informa se a ação esta ativa ou não | OPERACIONAL | — |
| CODROTINAEXECUTAR | NUMBER(4,0) | Código da rotina que será executada na ação | OPERACIONAL | — |
| PARAMEXECUCAO | VARCHAR2(100) | Parâmetros para execução da rotina | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadatro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
