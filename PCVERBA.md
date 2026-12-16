# 📊 Tabela: PCVERBA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMVERBA | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTEMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FORMAPGTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| REFERENCIA | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| REFERENCIA1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| DTVENC | DATE | Sem descrição | OPERACIONAL | — |
| TIPOQUITACAO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| DTQUITACAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DINHEIRO | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| OUTROS | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| ORIGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SUPERVFORNEC | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| REPFORNEC | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| RGREPFORNEC | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CPFREPFORNEC | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATAEDICAO | DATE | Sem descrição | OPERACIONAL | — |
| VPAGO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODFUNCQUITACAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PROGRAMAQUITACAO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| DTULTPAGTO | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEVFORNEC | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTAPURACAO | DATE | Indica a data de apuração da verba rebaixa CMV. | OPERACIONAL | — |
| DTCANCEL | DATE | Indica a data de de cancelamento da verba. | OPERACIONAL | — |
| CODTIPOVERBA | NUMBER(10,0) | Indica o código do tipo da verba. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Indica o número da rotina que alterou o registro. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Indica a matrícula do funcionário que realizou o cancelamento de verba. | OPERACIONAL | — |
| DTCADASTRO | DATE | Indica a data de casdastro. | OPERACIONAL | — |
| NUMVIAS | NUMBER(2,0) | Número de vezes que foi emitida a autorização aplicação de verba. | OPERACIONAL | — |
| CODGRUPOAVARIA | NUMBER(8,0) | Codigo do grupo de avaria a qual a verba esta vinculada | OPERACIONAL | — |
| ORIGEMVERBA | NUMBER(22,0) | Campo utilizado para identificar a verba de origem quando ocorrer a transferencia entre filiais | OPERACIONAL | — |
| HISTORICOTRANSFERENCIA | VARCHAR2(4000) | Campo utilizado para registrar os históricos das transferências de verbas entre filiais | OPERACIONAL | — |
| MOTIVOTRANSFERENCIA | VARCHAR2(4000) | Campo utilizado para registrar o motivo da transferência da verba entre filiais | OPERACIONAL | — |
| DATATRANSFERENCIA | DATE | Campo utilizado para registrar a data da transferência da verba entre filiais | OPERACIONAL | — |
| UTILIZAVERBAMULTIFILIAL | VARCHAR2(1) | Indica se a verba utiliza multifilial | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Campo para gravar o codigo do comprador | OPERACIONAL | — |
| CODCONTAFUNDOMULTIFILIAL | NUMBER(10,0) | Campo para gravar o codigo da conta do fundo multifilial | OPERACIONAL | — |
| ALIMENTAFUNDOMULTIFILIAL | VARCHAR2(1) | Campo para gravar o histórico do parâmetro da rotina 202. | OPERACIONAL | — |
| VERBAREBCMVAPURAR | VARCHAR2(1) | Campo para gravar se a verba é para rebaixa de cmv a apurar. | OPERACIONAL | — |
| APLICVERBAREBCUSTO | VARCHAR2(1) | Campo para gravar o histórico do parâmetro da rotina 202. | OPERACIONAL | — |
| ASSINATURACONTRATO | VARCHAR2(1) | Campo aonde grava se o contrato de verba esta assinado ou não | OPERACIONAL | — |
| CODUSURASSINATURA | NUMBER(8,0) | Matricula do usuário que assinou a verba | OPERACIONAL | — |
| DTATUASSINATURA | DATE | Data da assinatura da verba | OPERACIONAL | — |
| CODUSURDESASSINATURA | NUMBER(8,0) | Matricula do usuário que desassinou a verba | OPERACIONAL | — |
| CONTRATO | BLOB | Sem descrição | OPERACIONAL | — |
| CODFUNCCRIACAO | NUMBER(8,0) | Código do funcionário que criou a verba. | OPERACIONAL | — |
| IDDOCUMENTOTAE | NUMBER(8,0) | Identificador do documento enviado no TAE | OPERACIONAL | — |
| NOMEDOCUMENTOTAE | VARCHAR2(50) | Nome do documento no repositório do TAE | OPERACIONAL | — |
| SITUACAODOCUMENTOTAE | VARCHAR2(30) | Situação do documento no repositório do TAE | OPERACIONAL | — |
| DTSINCRONIZACAOTAE | DATE | Data da última sincronização realizado no TAE para atualizar a situação do documento | OPERACIONAL | — |
| CODSITUACAODOCUMENTOTAE | NUMBER(2,0) | Código da situação do documento no repositório do TAE | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da marca dos produtos associados a verba. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
