# 📊 Tabela: PCLOGROTINASDESATUALIZADAS

> **Descrição (Oracle):** Log de rotinas desatualizadas sendo executada

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | VARCHAR2(40) | Apresenta codigo da rotina | OPERACIONAL | — |
| VERSAOCLIENTE | NUMBER(8,0) | Apresenta a versão da rotina do cliente | OPERACIONAL | — |
| MENORVERSAO | NUMBER(8,0) | Apresenta a menor versao que deve ser executada | OPERACIONAL | — |
| CODUSUARIO | NUMBER(4,0) | Apresenta o codigo do usuario | OPERACIONAL | — |
| DATA | DATE | Apresnta a data de lancamento | OPERACIONAL | — |
| USUARIOMAQUINA | VARCHAR2(30) | Apresenta o usuario que esta logado na maquina da máquina | OPERACIONAL | — |
| MAQUINA | VARCHAR2(30) | Apresenta a maquina que esta desatualizada | OPERACIONAL | — |
| EXECUTANDOLOCALMENTE | VARCHAR2(1) | Apresenta se o usuario esta executando localmente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
