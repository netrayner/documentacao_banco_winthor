# 📊 Tabela: PCCOBCARTAOFILIAL

> **Descrição (Oracle):** Tabela de Taxa e Cobrança de Cartão da Filial.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de cobrança. | OPERACIONAL | — |
| PERCTXADMINCC | NUMBER(5,2) | Táxa de administração do cartão. | OPERACIONAL | — |
| QTPARCELAS | NUMBER(4,0) | Quantidade de parcelas do cartão de crédito. | OPERACIONAL | — |
| FAIXAINIQTPARCTXADM | NUMBER(4,0) | FAIXA INICIAL DE PASRCELAS PARA IDENTIFICAÇÃO DA TAXA DE ADMINISTRAÇÃO A SER UTILIZADA, NO FECHAMENTO DO CHECKOUT. | OPERACIONAL | — |
| FAIXAFIMQTPARCTXADM | NUMBER(4,0) | FAIXA FINAL DE PASRCELAS PARA IDENTIFICAÇÃO DA TAXA DE ADMINISTRAÇÃO A SER UTILIZADA, NO FECHAMENTO DO CHECKOUT. | OPERACIONAL | — |
| PARCELAUNICAOPERADORA | VARCHAR2(1) | Gerar única parcela a receber da operadora | OPERACIONAL | — |
| GERARPARCELAUNICARECEBEDOR | VARCHAR2(1) | Quando a cobrança for cartão de crédito, deve ser possível definir se deve ser gerado somente uma única parcela a receber da operador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
