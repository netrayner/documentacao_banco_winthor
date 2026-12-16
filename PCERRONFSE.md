# 📊 Tabela: PCERRONFSE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Transação da Movimentação | OPERACIONAL | — |
| MOVIMENTO | VARCHAR2(1) | Movimento E e S | OPERACIONAL | — |
| CODMENSAGEM | NUMBER(6,0) | Código Mensagem com vinculo PCMENSAGEMNFSE | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(10,0) | Código Auxiliar | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Descrição da Mesnagm | OPERACIONAL | — |
| CODMENSAGEMPREFEITURA | VARCHAR2(100) | Código da Mensagem na Prefeitura | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
