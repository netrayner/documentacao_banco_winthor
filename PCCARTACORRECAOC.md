# 📊 Tabela: PCCARTACORRECAOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCARTACORRECAO | NUMBER(10,0) | Número Sequencial Identificador da Carta de Correção | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da Transação da Nota Fiscal | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Espéci da Carta de Correção | OPERACIONAL | — |
| MOVIMENTO | VARCHAR2(1) | Movimento da Nota Saída ou Entrada | OPERACIONAL | — |
| DATACARTACORRECAO | DATE | Data da Carta de Correção | OPERACIONAL | — |
| AMBIENTECARTACORRECAO | VARCHAR2(1) | Ambienta da Carta de Correção | OPERACIONAL | — |
| SITUACAOCCE | NUMBER(5,0) | Situação da Carta de Correção | OPERACIONAL | — |
| CHAVECCE | VARCHAR2(65) | Chave da Carta de Correção | OPERACIONAL | — |
| PROTOCOLOCCE | VARCHAR2(20) | Protocolo da Carta de Correção | OPERACIONAL | — |
| CODUSUARIOINCLUSAO | NUMBER(8,0) | Codigo do usuario que fez a carta de correção | OPERACIONAL | — |
| CODUSUARIOALTERACAO | NUMBER(8,0) | Codigo do usuario que alterou a carta de correção | OPERACIONAL | — |
| NUMEROSEQUENCIA | NUMBER(8,0) | Número de sequência de envio para sefaz | OPERACIONAL | — |
| ENVIADOEMAIL | VARCHAR2(1) | Enviado email Cce | OPERACIONAL | — |
| TIPODOC | NUMBER(1,0) | Tipo documento NFE=0 e CTE=1 | OPERACIONAL | — |
| VERSAOLAYOUTNFE | VARCHAR2(5) | Versão do layout do arquivo na Sefaz | OPERACIONAL | — |
| CODIGONUMERICOCHAVE | VARCHAR2(8) | Código númerico que compoem a chave | OPERACIONAL | — |
| TIPOIMPRESSAO | VARCHAR2(1) | Tipo de impressão (retrato ou paisagem) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
