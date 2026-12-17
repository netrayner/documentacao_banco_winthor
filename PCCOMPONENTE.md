# 📊 Tabela: PCCOMPONENTE

> **Descrição (Oracle):** Tabela de componentes para auto peças

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOMP | NUMBER(6,0) | Código do componente | CHAVE PRIMÁRIA (PK) | — |
| CODPRODBASE | NUMBER(6,0) | Código do produto base | OPERACIONAL | — |
| CODPRODCOMP | VARCHAR2(20) | Código do produto componente | OPERACIONAL | — |
| CADASTRO | VARCHAR2(1) | Cadastro | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(1000) | Observação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
