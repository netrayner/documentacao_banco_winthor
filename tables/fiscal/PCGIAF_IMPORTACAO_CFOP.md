# 📊 Tabela: PCGIAF_IMPORTACAO_CFOP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAPURGIAF_IMPORTACAO | NUMBER | Código da Apuração do GIAF para a Importação | CHAVE ESTRANGEIRA (FK) | [PCGIAF_IMPORTACAO](../compras/PCGIAF_IMPORTACAO.md) |
| CODGIAF_IMP_CFOP | NUMBER | Código do CFOP do GIAF para a Importação | CHAVE PRIMÁRIA (PK) | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal Operacional CFOP | OPERACIONAL | — |
| INCENTIVADO | VARCHAR2(2) | Definição do Incentivo do CFOP | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
