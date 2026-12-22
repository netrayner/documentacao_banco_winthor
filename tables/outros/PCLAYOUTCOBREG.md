# 📊 Tabela: PCLAYOUTCOBREG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Codigo | CHAVE PRIMÁRIA (PK) | — |
| CODLAYOUTMAG | NUMBER | Ligação com o layout de arquivo magnético | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTCOB](PCLAYOUTCOB.md) |
| LOTE | NUMBER | Lote | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(2) | HA - Header de arquivo, HL - Header de lote, D - Detalhe, TL - Trailer de lote, TA - Trailer de arquivo | OPERACIONAL | — |
| CODTIPOPAGAMENTO | NUMBER | Codigo do tipo do pagamento | CHAVE ESTRANGEIRA (FK) | [PCFORMAPAGTO](PCFORMAPAGTO.md) |
| SEGMENTO | VARCHAR2(5) | A identificação do segmento é uma letra. Um lote pode conter vários segmentos. | OPERACIONAL | — |
| ORDEMDETALHES | NUMBER | Ordem de detalhes | OPERACIONAL | — |
| VARQUEFALTAM | VARCHAR2(200) | Listas de variáveis obrigatórias que faltam nas posições do layout | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
