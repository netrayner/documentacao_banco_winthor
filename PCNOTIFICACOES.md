# 📊 Tabela: PCNOTIFICACOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Sequencial da justificativa | CHAVE PRIMÁRIA (PK) | — |
| CODIGOROTINA | NUMBER(4,0) | Código da rotina do winthor | OPERACIONAL | — |
| DATAHORACADASTRO | DATE | Data e hora da inclusão do registro | OPERACIONAL | — |
| VERSAOERRO | VARCHAR2(15) | Versão de erro da rotina do winthor | OPERACIONAL | — |
| VERSAOSOLUCAO | VARCHAR2(15) | Versao de correção da rotina do winthor | OPERACIONAL | — |
| MENSAGEM | BLOB | Mensagem que será apresentada para o usuario durante a abertura do winthor | OPERACIONAL | — |
| BLOQUEIAABERTURAROTINA | VARCHAR2(1) | Bloqueia ou não a abertura da rotina durante a sua execução (S/N) | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Indica o tipo do cadastro que pode ser para F=FEED / R=RECALL | OPERACIONAL | — |
| DATAHORAPRIMEIRAEXECUCAO | DATE | Data e hora da primeira execução da rotina no cliente | OPERACIONAL | — |
| BLOQUEAREXECUCAOEMDIAS | NUMBER(3,0) | Bloqueia a execução da rotina em x dias | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Indica o status atual do registro que pode ser: N=NOVO, R=REJEITADO, A=APROVADO | OPERACIONAL | — |
| SEQUENCIAANULADA | NUMBER(10,0) | Número da sequêencia que sera anulada | OPERACIONAL | — |
| VERSAOERRONUMERICO | NUMBER(12,0) | Versão do erro em formato numérico | OPERACIONAL | — |
| VERSAOSOLUCAONUMERICO | NUMBER(12,0) | Versão de correção em formato numérico | OPERACIONAL | — |
| CODIGOROTINADEP | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OPCAO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
