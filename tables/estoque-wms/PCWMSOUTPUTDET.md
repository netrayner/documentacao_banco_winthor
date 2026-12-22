# 📊 Tabela: PCWMSOUTPUTDET

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | CHAR(1) | Tipo do documento | OPERACIONAL | — |
| NUMERO | NUMBER(10,0) | Número do documento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Quantidade separada | OPERACIONAL | — |
| QTRECEBIDA | NUMBER(20,6) | Quantidade recebida | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Quantidade avariada | OPERACIONAL | — |
| QTCORTE | NUMBER(20,6) | Quantidade cortada | OPERACIONAL | — |
| DTEMISSAO | DATE | Data da emissão | OPERACIONAL | — |
| SEMAFORO | NUMBER(2,0) | Status do registro | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Data último processamento | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Número do lote | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número da o.s. | OPERACIONAL | — |
| NUMPALETE | NUMBER(6,0) | Número do palete | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
