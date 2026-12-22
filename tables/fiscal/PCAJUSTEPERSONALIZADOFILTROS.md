# 📊 Tabela: PCAJUSTEPERSONALIZADOFILTROS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCADASTROAJUSTE | NUMBER(9,0) | Código do registro principal | OPERACIONAL | — |
| REGISTRO | VARCHAR2(15) | Identifica o tpo do registro | OPERACIONAL | — |
| CAMPO | VARCHAR2(20) | Identifica o campo  que está sendo gravado | OPERACIONAL | — |
| VALOR_TEXTO | VARCHAR2(1000) | Define o valor no formato texto | OPERACIONAL | — |
| VALOR_DATA | DATE | Define o valor no formato Data | OPERACIONAL | — |
| VALOR_NUM | NUMBER(20,6) | Define o valor no formato Numero | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
