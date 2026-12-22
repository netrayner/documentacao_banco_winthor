# 📊 Tabela: PCDEVAVARIAI

> **Descrição (Oracle):** Tabela para Cadastro de Trocas e Avarias de Fornecedor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída avaria. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto que será devolvido em avaria | CHAVE PRIMÁRIA (PK) | — |
| QTAVARIA | NUMBER(20,6) | Qtde. Avariada que será devolvida | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o código da filial. | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Numero de sequencia lançamento. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(20,0) | Número de transação da Nota Fiscal de Entrada. | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
