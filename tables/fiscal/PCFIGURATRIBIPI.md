# 📊 Tabela: PCFIGURATRIBIPI

> **Descrição (Oracle):** Tabela de Figura tributaria do IPI (PCFIGURATRIBIPI).

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFIGURAIPI | NUMBER(8,0) | Código da figura tributária. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Descrição da figura tributaria. | OPERACIONAL | — |
| CODSITTRIBIPIENT | NUMBER(3,0) | Cód.Sit.Trib.IPI Entrada. | OPERACIONAL | — |
| CODSITTRIBIPISAID | NUMBER(3,0) | Cód.Sit.Trib.IPI Saída. | OPERACIONAL | — |
| GERABASEALIQZERO | VARCHAR2(1) | Gerar Base de Cálculo do IPI com Aliquota Zero | OPERACIONAL | — |
| CODENQENTRADA | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| CODENQSAIDA | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
