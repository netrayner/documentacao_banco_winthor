# 📊 Tabela: PCBAIXACARTAOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBAIXACARTAO | NUMBER(10,0) | Código da baixa | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Código da moeda | OPERACIONAL | — |
| NOMELAYOUT | VARCHAR2(100) | Nome Layout baixa | OPERACIONAL | — |
| DATAIMPORTACAO | DATE | Data da importação do arquivo | OPERACIONAL | — |
| HORAIMPORTACAO | VARCHAR2(10) | Hora da importação do arquivo | OPERACIONAL | — |
| CODUSURIMPORTACAO | NUMBER(8,0) | Código do usuário que realizou a importação | OPERACIONAL | — |
| DATABAIXA | DATE | Data da baixa do arquivo | OPERACIONAL | — |
| HORABAIXA | VARCHAR2(10) | Hora da baixa do arquivo | OPERACIONAL | — |
| CODUSURBAIXA | NUMBER(8,0) | Código do usuário que realizou a baixa | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número da transação na pcprest | OPERACIONAL | — |
| NOMEDOARQUIVO | VARCHAR2(100) | Nome do arquivo | OPERACIONAL | — |
| BANCOARQUIVO | VARCHAR2(1) | Flag para identificar o banco do arquivo | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(5) | Tipo de Registro do arquivo | OPERACIONAL | — |
| DTCRIACAO | VARCHAR2(10) | Data.Criação do Arquivo | OPERACIONAL | — |
| HRCRIACAO | VARCHAR2(10) | Hora de Criação do arquivo | OPERACIONAL | — |
| DTINICIO | VARCHAR2(10) | Data Fim do Arquivo | OPERACIONAL | — |
| DTFIM | VARCHAR2(10) | Data Fim do Arquivo | OPERACIONAL | — |
| VERSAOLAYOUT | VARCHAR2(10) | Versão do Layout | OPERACIONAL | — |
| CODIDREDE | VARCHAR2(5) | Cód.Identificação da rede | OPERACIONAL | — |
| NUMSEQARQUIVO | VARCHAR2(16) | Número sequencial de linhas do arquivo | OPERACIONAL | — |
| NUMSEQREGARQUIVO | VARCHAR2(5) | Número sequencial da geração do arquivo | OPERACIONAL | — |
| CODLAYOUT | NUMBER(8,0) | Códígo do Layout | OPERACIONAL | — |
| ESTABMATRIZ | NUMBER(10,0) | Código do Estabelacimento matriz | OPERACIONAL | — |
| EMPRESAADQUIRENTE | VARCHAR2(5) | Empresa adquirente | OPERACIONAL | — |
| USOCIELO | VARCHAR2(177) | De uso da cielo | OPERACIONAL | — |
| CAIXAPOSTAL | VARCHAR2(20) | Caixa Postal | OPERACIONAL | — |
| VAN | VARCHAR2(1) | VAN | OPERACIONAL | — |
| OPCAOEXTRATO | VARCHAR2(2) | Opção de extrato do arquivo Tipo de Arquivo | OPERACIONAL | — |
| LIVRE | VARCHAR2(1000) | Texto livre | OPERACIONAL | — |
| TIPOMOVIMENTO | VARCHAR2(50) | TIPO DE MOVIMENTO OPERADORA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
