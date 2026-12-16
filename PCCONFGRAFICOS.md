# 📊 Tabela: PCCONFGRAFICOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(9,0) | Código do grafico | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição do grafico | OPERACIONAL | — |
| CABECALHO | VARCHAR2(100) | Cabeçalho para rotina | OPERACIONAL | — |
| EIXO_X | VARCHAR2(100) | campo de eixo x | OPERACIONAL | — |
| EIXO_Y | VARCHAR2(100) | campo de eixo y | OPERACIONAL | — |
| USER_CONF | NUMBER(9,0) | usuario | OPERACIONAL | — |
| DATA | DATE | data alteração | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | status | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
