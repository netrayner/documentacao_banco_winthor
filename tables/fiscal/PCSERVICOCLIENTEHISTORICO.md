# 📊 Tabela: PCSERVICOCLIENTEHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAMODIFICACAO | DATE | Data que a modificação ocorreu | OPERACIONAL | — |
| USUARIOLOGADO | VARCHAR2(255) | Email do usuário que modificou | OPERACIONAL | — |
| RESULTADOOPERACAO | VARCHAR2(50) | Resultado da operação: SUCESSO, FALHA | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição da operação | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(255) | Tipo da operação | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Código identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](../vendas/PCSERVICOCLIENTE.md) |
| CODHISTORICO | NUMBER(10,0) | Código identificador do histórico | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
