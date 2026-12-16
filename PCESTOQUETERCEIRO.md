# 📊 Tabela: PCESTOQUETERCEIRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial de origem da venda TV-10. | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código de depósito na filial de origem da venda TV-10. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto em trânsito. | OPERACIONAL | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade do produto em trânsito. | OPERACIONAL | — |
| CODFILIALDESTINO | VARCHAR2(2) | Código da filial de destino da venda TV-10. | OPERACIONAL | — |
| CNPJDESTINO | VARCHAR2(14) | Informa o CNPJ relacionado ao CODFILIAL da filial de destino da venda TV-10. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
