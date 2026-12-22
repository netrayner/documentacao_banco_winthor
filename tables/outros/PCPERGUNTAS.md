# 📊 Tabela: PCPERGUNTAS

> **Descrição (Oracle):** Tabela de perguntas para questionário de qualificação(Fornecedor ou Clientes)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPERGUNTA | NUMBER(6,0) | Indica o código da pergunta. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(150) | Indica a descrição da pergunta. | OPERACIONAL | — |
| TIPO | NUMBER(1,0) | Indica o tipo da pergunta. | OPERACIONAL | — |
| QUALIFICACAO | VARCHAR2(1) | Indica a pergunta de qualificação. | OPERACIONAL | — |
| AVALIACAO | VARCHAR2(1) | Indica a pergunta de avaliação. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica a pergunta esta ativa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
