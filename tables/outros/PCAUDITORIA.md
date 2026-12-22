# 📊 Tabela: PCAUDITORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMAUDITORIA | NUMBER(8,0) | Indica o número auditoria por veículo. | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Indiaca a data de cadastro. | OPERACIONAL | — |
| DTFINALIZADA | DATE | Indica a data de finalização. | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Indica o código do veículo. | OPERACIONAL | — |
| CODFUNCFINALIZADA | NUMBER(8,0) | Indica o código usuário responsável pela finalização. | OPERACIONAL | — |
| DIVERGENCIA | VARCHAR2(1) | Indica data de finalizada com divergência. | OPERACIONAL | — |
| QTCONF | NUMBER(18,4) | Produtos com Divergencia | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
