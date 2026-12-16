# 📊 Tabela: PCGIAF_IMPORTACAO_PROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAPURGIAF_IMPORTACAO | NUMBER | Código da Apuração do GIAF para a Importação | CHAVE ESTRANGEIRA (FK) | [PCGIAF_IMPORTACAO](PCGIAF_IMPORTACAO.md) |
| CODGIAF_IMP_PROD | NUMBER | Código do Produto do GIAF para a Importação | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
