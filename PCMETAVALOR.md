# 📊 Tabela: PCMETAVALOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMETAVALOR | NUMBER(6,0) | Cód. oo valor da meta cadastrada. | CHAVE PRIMÁRIA (PK) | — |
| CODMETAPRODUTIVIDADE | NUMBER(6,0) | Cód. da produtividade que meta está relacionada | OPERACIONAL | — |
| VLINICIAL | NUMBER(20,6) | Valor inicial | OPERACIONAL | — |
| VLFINAL | NUMBER(20,6) | Valor final | OPERACIONAL | — |
| VLAPAGAR | NUMBER(20,6) | Valor a pagar | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
