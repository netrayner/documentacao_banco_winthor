# 📊 Tabela: PCINT_ESTOQUE_LOTE_DEPOSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGODEPOSITOWMS | NUMBER(10,0) | Código Depósito WMS | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(1) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Número do Lote | CHAVE PRIMÁRIA (PK) | — |
| DTVALIDADE | DATE | Data de Validade | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Data de Fabricação | OPERACIONAL | — |
| QUANTIDADE | NUMBER(22,8) | Quantidade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
