# 📊 Tabela: PCCADFUNDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFUNDO | NUMBER(6,0) | gerado pela nova rotina para identificar o fundo | OPERACIONAL | — |
| CODFILIALPADRAO | VARCHAR2(2) | Código da filial padrão cadastrada na rotina | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código das filiais que fazem parte do fundo | OPERACIONAL | — |
| NOME | VARCHAR2(100) | Nome cadastrado para o fundo | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Campo para cadastro daconta do fundo MultiFilial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
