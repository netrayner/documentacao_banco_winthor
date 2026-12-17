# 📊 Tabela: PCWMSCODBARRAS

> **Descrição (Oracle):** Cadastro de Códigos de barras WMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODPRODUTO | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| CODBARRAS | VARCHAR2(20) | Código de Barras | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Indica a unidade do produto (UN, CX) | OPERACIONAL | — |
| QTUNIT | NUMBER(18,6) | Quantidade de unidade/caixa | OPERACIONAL | — |
| TIPO | CHAR(1) | Tipo do Código Barras | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
