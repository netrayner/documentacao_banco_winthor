# 📊 Tabela: PCSNGPCTRANSCAB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(12,0) | Número da Transação | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| DTMOV | DATE | Data do Movimento | OPERACIONAL | — |
| TIPOTRANS | VARCHAR2(1) | Tipo de Transação | OPERACIONAL | — |
| CODTIPORECEIT | NUMBER(1,0) | Código do Tipo de Receituário | OPERACIONAL | — |
| NUMNOTIFMED | VARCHAR2(10) | Número da Notificação de Medicamento | OPERACIONAL | — |
| DTPRESCRICAO | DATE | Data da Prescrição | OPERACIONAL | — |
| NOMEPRESCRIT | VARCHAR2(100) | Nome Prescritor | OPERACIONAL | — |
| TIPOCONSPROF | VARCHAR2(6) | Conselho Profissional do Prescritor | OPERACIONAL | — |
| NUMREGPROF | VARCHAR2(30) | Número do Registro Profissional do Prescritor | OPERACIONAL | — |
| UFCONSPROF | VARCHAR2(2) | UF Conselho Profissional Prescritor | OPERACIONAL | — |
| CODTIPOUSOMED | NUMBER(1,0) | Código Tipo de Uso Medicamento | OPERACIONAL | — |
| NOMECOMPR | VARCHAR2(100) | Nome Comprador | OPERACIONAL | — |
| CODTIPODOCUM | NUMBER(2,0) | Código do Tipo de Documento do Comprador | OPERACIONAL | — |
| TIPOORGAOEXP | VARCHAR2(8) | Orgão Expedidor do Documento do Comprador | OPERACIONAL | — |
| NUMDOCUM | VARCHAR2(30) | Número do Documento do Comprador | OPERACIONAL | — |
| UFDOCUM | VARCHAR2(2) | UF Emissão do Documento do Comprador | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuário | OPERACIONAL | — |
| DTULTALT | DATE | Data da Última Alteração | OPERACIONAL | — |
| CODTIPOPERFIS | NUMBER(2,0) | Código do Tipo de Operação Fiscal | OPERACIONAL | — |
| NUMNOTA | NUMBER(9,0) | Número da Nota Fiscal | OPERACIONAL | — |
| DTEMISS | DATE | Data de Emissão da Nota Fiscal | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Série | OPERACIONAL | — |
| CODEMITENTE | NUMBER(6,0) | Código do Emitente | OPERACIONAL | — |
| CODTIPMOTPERDA | NUMBER(2,0) | Código do Tipo de Motivo de Perda | OPERACIONAL | — |
| SEQEXP | NUMBER(10,0) | Sequência de Exportação | OPERACIONAL | — |
| CPFCOMPR | VARCHAR2(14) | CPF do Comprador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
