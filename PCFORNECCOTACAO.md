# 📊 Tabela: PCFORNECCOTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Indica o número da cotação. | CHAVE PRIMÁRIA (PK) | [PCCOTACAO](PCCOTACAO.md) |
| SITUACAO | VARCHAR2(1) | Situação da cotação A-aberta ou F-fechada. | OPERACIONAL | — |
| CODPARCELA | NUMBER(6,0) | Código de prazo de pagamento cadastro pela rotina 256 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
