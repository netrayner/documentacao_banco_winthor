# 📊 Tabela: PCTEMP_ENTRADA_ESTOQUE

> **Descrição (Oracle):** Tabela temporaria para obtenção de entradas sobre estoque

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Núm. Transação da entrada | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto de entrada | CHAVE PRIMÁRIA (PK) | — |
| QTCONT | NUMBER(20,6) | Quantidade considerada | OPERACIONAL | — |
| GERAR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
