# 📊 Tabela: PCMOVESTOQUEWMSSAAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDENTIFICADOR | NUMBER(10,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODOPER | VARCHAR2(2) | Tipo de Operação: Entrada/Saída | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade do ajuste | OPERACIONAL | — |
| ORIGEM | VARCHAR2(50) | Origem Movimentação | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Número do lote | OPERACIONAL | — |
| DATAVALIDADE | DATE | Data de validade | OPERACIONAL | — |
| DATACRIACAO | DATE | Data de criação | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| DTFINALIZACAO | DATE | DTFINALIZACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
