# 📊 Tabela: PCCOLECAOVARIAVEISTRIBI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOLECAOVAR | NUMBER(4,0) | Codigo da coleção de variaveis mesmo do cabeçalho PCCOLECAOVARIAVEISTRIBC | OPERACIONAL | — |
| NOMEVARIAVEL | VARCHAR2(80) | NOME DA VARIAVEL | OPERACIONAL | — |
| DESCRICAOLIVRE | VARCHAR2(80) | Descrição da variavel | OPERACIONAL | — |
| VALOR | NUMBER(8,4) | Valor da variavel utilizado para o calculo do cmv | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação da coleção | OPERACIONAL | — |
| DTULTALT | DATE | Data da ultima alteração | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina que realizou o cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
