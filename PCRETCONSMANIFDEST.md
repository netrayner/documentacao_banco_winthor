# 📊 Tabela: PCRETCONSMANIFDEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave Nfe | OPERACIONAL | — |
| NSU | NUMBER(15,0) | NSU | OPERACIONAL | — |
| DATAREQUISICAO | DATE | Daata e Hora da requisição | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente Nfe | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação NFe | OPERACIONAL | — |
| IDLOTE | NUMBER(10,0) | Id Lote | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Mensagem / descrição da situação da consulta da nota | OPERACIONAL | — |
| XMLRETORNO | CLOB | Contém o XML retornado pela SEFAZ. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
