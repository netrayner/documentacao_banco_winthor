# 📊 Tabela: PCGIAF_INDUSTRIA_PROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAPURGIAF_INDUSTRIA | NUMBER | Código da Apuração do GIAF para a Indústria | CHAVE ESTRANGEIRA (FK) | [PCGIAF_INDUSTRIA](PCGIAF_INDUSTRIA.md) |
| CODGIAF_IND_PROD | NUMBER | Código do Produto do GIAF para a Indústria | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
