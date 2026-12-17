# 📊 Tabela: PCBLOCORECIBO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(7,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(6,0) | Cobrador | OPERACIONAL | — |
| NUMRECIBOINICIAL | NUMBER(6,0) | Nº inicial do recibo | OPERACIONAL | — |
| NUMRECIBOFINAL | NUMBER(6,0) | Nº final do recibo | OPERACIONAL | — |
| PROXNUMRECIBO | NUMBER(6,0) | Próximo nº de recibo | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
