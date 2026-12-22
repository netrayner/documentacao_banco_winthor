# 📊 Tabela: PCROTINAVERSAO

> **Descrição (Oracle):** Apresenta os dados para validação da versão das rotinas

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(4,0) | Apresenta codigo da rotina | OPERACIONAL | — |
| PERMITECONTINUAR | VARCHAR2(1) | Apresenta se e permitido continuar mesmo estando desatualizada | OPERACIONAL | — |
| VERSAOCLIENTE | NUMBER(8,0) | Apresenta a versão da rotina do cliente | OPERACIONAL | — |
| MENORVERSAO | NUMBER(8,0) | Apresenta a menor versao que deve ser executada | OPERACIONAL | — |
| DATA | DATE | Apresnta a data de lancamento | OPERACIONAL | — |
| CODROTINALANC | NUMBER(4,0) | Apresenta o codigo da rotina da ultima atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
