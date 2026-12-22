# 📊 Tabela: PCLOGPKGESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de entrada | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de saída | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial de Venda | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código Filial Retira | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Código Filial Nota Fiscal | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do  produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Número da transação do item | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade Gerencial | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Quantidade Contábil | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Quantidade Avária | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade Bloqueada | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código operação | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status | OPERACIONAL | — |
| MOVESTOQUEGERENCIAL | VARCHAR2(1) | Movimenta Estoque Gerencial | OPERACIONAL | — |
| MOVESTOQUECONTABIL | VARCHAR2(1) | Movimenta Estoque Contábil | OPERACIONAL | — |
| MENSAGEM | CLOB | Mensagem de erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
