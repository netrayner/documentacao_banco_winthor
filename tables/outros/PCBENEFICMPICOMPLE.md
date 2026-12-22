# 📊 Tabela: PCBENEFICMPICOMPLE

> **Descrição (Oracle):** Tabela de Movimentação da Materia Prima

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBENEFICMPI | NUMBER(8,0) | Código da matéria prima desdobrada | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedido de materia prima | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODPROD | NUMBER(10,0) | Código da materia prima | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODPROD | NUMBER(10,0) | Código da materia prima | CHAVE ESTRANGEIRA (FK) | [PCPRODUT](../core/PCPRODUT.md) |
| CODPROD | NUMBER(10,0) | Código da materia prima | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODPROD | NUMBER(10,0) | Código da materia prima | CHAVE ESTRANGEIRA (FK) | [PCPRODUT](../core/PCPRODUT.md) |
| NUMSEQ | NUMBER(5,0) | Número sequencial dos itens | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| NUMPEDPA | NUMBER(10,0) | Número do pedido de produto acabado | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |
| CODPRODPA | NUMBER(10,0) | Código do produto acabado | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |
| NUMSEQPA | NUMBER(5,0) | Número sequencial dos itens | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |

---
*Documentação gerada automaticamente.*
