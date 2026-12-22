# 📊 Tabela: PCGIAF_DISTRIBUICAO_CFOP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAPURGIAF_DISTRIBUICAO | NUMBER | Código da Apuração do GIAF para a Distribuição | CHAVE ESTRANGEIRA (FK) | [PCGIAF_DISTRIBUICAO](PCGIAF_DISTRIBUICAO.md) |
| CODGIAF_DIS_CFOP | NUMBER | Código do CFOP do GIAF para a Distribuição | CHAVE PRIMÁRIA (PK) | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal Operacional CFOP | OPERACIONAL | — |
| INCENTIVADO | VARCHAR2(2) | Definição do Incentivo do CFOP | OPERACIONAL | — |
| CODINFITEM | VARCHAR2(8) | Código descrição do ajuste | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
