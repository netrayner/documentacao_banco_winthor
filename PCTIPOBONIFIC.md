# 📊 Tabela: PCTIPOBONIFIC

> **Descrição (Oracle):** Tabela de tipo de bonificação

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBNF | NUMBER(6,0) | Código do tipo de bonificação. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descrição do tipo de bonificação. | OPERACIONAL | — |
| MOVIMENTACCRCA | VARCHAR2(1) | MOVIMENTA CONTA CORRENTE DO RCA | OPERACIONAL | — |
| BONIFPADRAO | VARCHAR2(1) | VERIFICA SE A BONIFICAÇÃO CORRENTE É A PADRÃO DENTRE AS DEMAIS. | OPERACIONAL | — |
| CALCULAIPI | VARCHAR2(1) | Calcula IPI ¿ Se irá calcular IPI para o tipo de bonificação. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Conta gerencial que deve ser lançado a bonificação ao faturar o pedido bonificado | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| ISENTOCBSIBS | VARCHAR2(1) | Define se vai ser isento ou não de ibs e cbs | OPERACIONAL | — |
| CALCULAST | VARCHAR2(1) | Define se o tipo de bonificação irá calcular ST | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
