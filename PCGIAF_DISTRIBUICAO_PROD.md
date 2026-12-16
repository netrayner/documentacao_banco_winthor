# 📊 Tabela: PCGIAF_DISTRIBUICAO_PROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAPURGIAF_DISTRIBUICAO | NUMBER | Código da Apuração do GIAF para a Distribuição | CHAVE ESTRANGEIRA (FK) | [PCGIAF_DISTRIBUICAO](PCGIAF_DISTRIBUICAO.md) |
| CODGIAF_DIS_PROD | NUMBER | Código do Produto do GIAF para a Distribuição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
