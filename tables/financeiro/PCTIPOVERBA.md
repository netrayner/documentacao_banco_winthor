# 📊 Tabela: PCTIPOVERBA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o cCódigo do tipo da conta. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Indica a descrição do tipo da verba. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Indica o código da conta gerencial. | OPERACIONAL | — |
| EMERCADORIA | VARCHAR2(1) | Indica o tipo mercadoria. | OPERACIONAL | — |
| EDINHEIRO | VARCHAR2(1) | Indica o tipo dinheiro. | OPERACIONAL | — |
| EDESCONTO | VARCHAR2(1) | Indica o tipo desconto. | OPERACIONAL | — |
| ECONTRATO | VARCHAR2(1) | Indica o tipo contrato. | OPERACIONAL | — |
| EREBAIXACUSTO | VARCHAR2(1) | Indica se e rebaixa de custo. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se esta ativo. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Indica a data de exclusão. | OPERACIONAL | — |
| EAPURACAO | VARCHAR2(1) | Indica se a verba utiliza apuração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
