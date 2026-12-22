# 📊 Tabela: PCCLICONTROLEVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Cód. Cliente | CHAVE PRIMÁRIA (PK) | — |
| CODTIPOCONTROLEVENDA | NUMBER(3,0) | Cód. Tipo Controle Venda | CHAVE PRIMÁRIA (PK) | — |
| NUMDOC | VARCHAR2(30) | Número Documento | OPERACIONAL | — |
| DTVALIDADE | DATE | Dt. Validade | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observações | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
