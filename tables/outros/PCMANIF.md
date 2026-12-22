# 📊 Tabela: PCMANIF

> **Descrição (Oracle):** Tabela para registro de manifestação, criada na rotina 1902 e solucionada na rotina 1905.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMANIF | NUMBER(8,0) | Número da manifestação. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(2,0) | Numero de sequência da manifestação. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente que registrou a manifestação. | OPERACIONAL | — |
| CONTATO | VARCHAR2(40) | Nome do contato no cliente. | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone do contato. | OPERACIONAL | — |
| MEIO | VARCHAR2(15) | Meio de comunicação que o cliente usou para registrar a manifestação. | OPERACIONAL | — |
| COMPORTAMENTO | VARCHAR2(15) | Comportamento do manifestante no momento do registro da manifestação. | OPERACIONAL | — |
| SITUACAO | VARCHAR2(2) | Situação da manifestação. Pode variar de acordo com o padrão de Call Center informado na rotina 132. | OPERACIONAL | — |
| DTAB | DATE | Data de abertura da manifestação. | OPERACIONAL | — |
| DTRE | DATE | Data de recebimento da manifestação. | OPERACIONAL | — |
| DTPR | DATE | Sem descrição | OPERACIONAL | — |
| DTSO | DATE | Sem descrição | OPERACIONAL | — |
| DTCO | DATE | Sem descrição | OPERACIONAL | — |
| DTRB | DATE | Sem descrição | OPERACIONAL | — |
| DTRT | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCAB | NUMBER(8,0) | Código do Operador que abriu a manifestação. | OPERACIONAL | — |
| CODFUNCRE | NUMBER(8,0) | Código do Operador que recebeu a manifestação. | OPERACIONAL | — |
| CODFUNCPR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCSO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCRB | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCRT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODSETORRT | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| MANIFESTACAO | VARCHAR2(4000) | Texto da manifestação. | OPERACIONAL | — |
| CODASSUNTO | NUMBER(4,0) | Código do assunto (criado na rotina 1904) que a manifestação pertence. | OPERACIONAL | — |
| CODSETORENVIAR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto mencionado no momento da abertura da manifestação (hoje gravado na tabela PCMANIFPROD).Mantido para compatibilidade com versões anteriores. | OPERACIONAL | — |
| PROVIDENCIA | VARCHAR2(4000) | Nesse campo é informado a maneira que a manifestação deverá ser solucionada. | OPERACIONAL | — |
| SOLUCAO | VARCHAR2(4000) | Campo para informar a maneira que a manifestação foi solucionada. | OPERACIONAL | — |
| COMUNICADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SATISFEITO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| RECEPTOR | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| REABERTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Cargo do contato na empresa do cliente. | OPERACIONAL | — |
| TEMPODECORRIDO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial para qual a manifestação está sendo registrada. | OPERACIONAL | — |
| NUMMANIFCOPIA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQCOPIA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DTCP | DATE | Sem descrição | OPERACIONAL | — |
| CODSETORCP | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCP | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTEXPIRA | DATE | Data em que a manifestação expirou. Os tempos para solução de uma manifestação são informados no cadastro de Assunto de Manifestação (rotina 1904). | OPERACIONAL | — |
| MEIOSOLUCAO | VARCHAR2(15) | Meio de Solução. | OPERACIONAL | — |
| CODFUNCDESTINATARIO | NUMBER(8,0) | Código Destinatário. | OPERACIONAL | — |
| DTVENC | DATE | Data de Vencimento. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação. | OPERACIONAL | — |
| INTERNO | VARCHAR2(1) | Manifestação Interno. | OPERACIONAL | — |
| ENVIARFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODRCA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista mencionado na manifestação. | OPERACIONAL | — |
| CODAJUDANTE | NUMBER(8,0) | Identifica o ajudate do motorista | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
