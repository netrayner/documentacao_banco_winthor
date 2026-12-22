# 📊 Tabela: PCAUDITORIAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMAUDITORIA | NUMBER(8,0) | Indica o número da auditoria por veículo. | CHAVE PRIMÁRIA (PK) | [PCAUDITORIA](PCAUDITORIA.md) |
| QTVEICULO | NUMBER(18,4) | Indica a quantidade do produto no veículo. | OPERACIONAL | — |
| QTCONF | NUMBER(20,6) | Indica a quantidade conferida do produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
