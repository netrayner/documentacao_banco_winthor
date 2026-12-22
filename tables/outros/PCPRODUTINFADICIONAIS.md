# 📊 Tabela: PCPRODUTINFADICIONAIS

> **Descrição (Oracle):** Cadastro de informações adionais do produto

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| SEQ | NUMBER(6,0) | Sequência | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo: aplicação, observação, Nº Original, Nº Original Anterior, Sinônimos. | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Ordem de vizualização das informações | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
