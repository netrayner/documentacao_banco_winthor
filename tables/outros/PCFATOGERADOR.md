# 📊 Tabela: PCFATOGERADOR

> **Descrição (Oracle):** Tabela de Fato gerador da integração.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFATOGERADOR | NUMBER(8,0) | Indica o código do fato gerador | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Indica o descrição do fato gerador | OPERACIONAL | — |
| SQLFATOGERADOR | CLOB | Indica o SQL do fato gerador responsável pela regra contábil | OPERACIONAL | — |
| TIPOLANCAMENTO | VARCHAR2(2) | Indica o tipo do fato gerador da movimentação | OPERACIONAL | — |
| OBSERVACAO | CLOB | Indica a observação do fato gerador. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
