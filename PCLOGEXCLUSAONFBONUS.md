# 📊 Tabela: PCLOGEXCLUSAONFBONUS

> **Descrição (Oracle):** Tabela de log da emissão do mapa das notas de simples remessa

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUARIO | NUMBER(8,0) | Cód. Usuario que exluiu as nf do bonus | OPERACIONAL | — |
| DATA | DATE | Data e hora da exclusão | OPERACIONAL | — |
| NUMBONUS | NUMBER(6,0) | Número do bonus | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Cód. Do produto | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação | OPERACIONAL | — |
| QTDE | NUMBER(20,6) | Qtde. estornada. | OPERACIONAL | — |
| QTDE_ANTERIOR | NUMBER(20,6) | Qtde. anterior | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
