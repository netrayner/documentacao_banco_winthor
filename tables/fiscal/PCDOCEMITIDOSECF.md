# 📊 Tabela: PCDOCEMITIDOSECF

> **Descrição (Oracle):** Armazena as informações dos cupons não fiscais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSERIEECF | VARCHAR2(20) | Número de Série do ECF | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMCAIXA | NUMBER(3,0) | Número do Caixa | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Valor do comprovante | OPERACIONAL | — |
| COO | NUMBER(10,0) | Contador de ordem | CHAVE PRIMÁRIA (PK) | — |
| GNF | NUMBER(10,0) | Geral de operação não fiscal | OPERACIONAL | — |
| GRG | NUMBER(10,0) | Geral de relatório gerencial | OPERACIONAL | — |
| CDC | NUMBER(10,0) | Comprovante de débito e crédito | OPERACIONAL | — |
| DENOMINICAO | VARCHAR2(2) | Tipo do Comprovante | OPERACIONAL | — |
| HORA | VARCHAR2(8) | Hora do Comprovante | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Exportação para Servidor | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de Exportação para o Servidor | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5. | OPERACIONAL | — |
| TIPODOC | VARCHAR2(2) | Tipo do documento emitido | OPERACIONAL | — |
| ALTERADO | VARCHAR2(1) | Indica se foi alterado | OPERACIONAL | — |
| COOORIGINAL | NUMBER(10,0) | Número do COO original | OPERACIONAL | — |
| DATASTRING | VARCHAR2(20) | Data string | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| NUMUSUARIOECF | NUMBER(4,0) | Indica o numero do usuario da ECF | OPERACIONAL | — |
| DATA | DATE | Data emissão documento | OPERACIONAL | — |
| DATAHORAEMISSAO | DATE | Data e hora de emissão de documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
