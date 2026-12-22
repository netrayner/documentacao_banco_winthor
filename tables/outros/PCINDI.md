# 📊 Tabela: PCINDI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINDENIZ | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| QTDEVOL | NUMBER(14,6) | Quantidade devolvida da indenização. | OPERACIONAL | — |
| NUMULTPED | NUMBER(10,0) | Número do Último Pedido de Venda do Produto. | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Indica a observação da troca (Indenização). | OPERACIONAL | — |
| NUMNOTAVENDA | NUMBER(10,0) | Número da nota fiscal de venda | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número transação pedido tv1 | OPERACIONAL | — |
| RECOLHER | VARCHAR2(1) | Quando marcado indica que a mercadoria será devolvida a empresa pelo cliente. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
