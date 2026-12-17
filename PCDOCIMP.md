# 📊 Tabela: PCDOCIMP

> **Descrição (Oracle):** Relação de documentos e modalidades utilizados no pedido de compra

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código sequencial de documento ou modalidade | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(80) | Descrição do documento ou modalidade | OPERACIONAL | — |
| PADRAO | VARCHAR2(1) | Define se é um documento padrão | OPERACIONAL | — |
| TIPODOC | VARCHAR2(1) | Define o tipo do documento: [D e M] | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
