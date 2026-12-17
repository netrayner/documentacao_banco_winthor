# 📊 Tabela: PCCONFIGSISTSITOPERLOG

> **Descrição (Oracle):** Tabela de Situações do Sistema de Pedido Eletrônico

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSISTEMA | VARCHAR2(20) | Código do Sistema | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| NUMREGIAO | NUMBER(4,0) | Número da Região | CHAVE PRIMÁRIA (PK) | — |
| TIPOCODIGO | VARCHAR2(2) | Tipo de Código | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | VARCHAR2(20) | Código relacionado ao Tipo de Código | CHAVE PRIMÁRIA (PK) | — |
| DTEXPORTACAO | DATE | Data de Exportação | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data da Importação | OPERACIONAL | — |
| SITUACAOEXPORTACAO | NUMBER(1,0) | Situação da Exportação | OPERACIONAL | — |
| SITUACAOIMPORTACAO | NUMBER(1,0) | Situação da Importação | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(255) | Observação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
