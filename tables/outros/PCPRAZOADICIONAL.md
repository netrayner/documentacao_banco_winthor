# 📊 Tabela: PCPRAZOADICIONAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DTINICIO | DATE | Início da vigência | OPERACIONAL | — |
| DTFIM | DATE | Fim da vigência | OPERACIONAL | — |
| NUMDIAS | NUMBER(4,0) | Número de dias | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da praça | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Código da atividade | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do rca | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| UTILIZADESCREDE | VARCHAR2(1) | Utilizadescrede | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário que efetuou o cadastro | OPERACIONAL | — |
| DATALANC | DATE | Data do cadastro | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário que efetuou a última alteração do cadastro | OPERACIONAL | — |
| DATAULTALTER | DATE | Data da última alteração do cadastro | OPERACIONAL | — |
| VLMINVENDA | NUMBER(18,3) | Valor mínimo de venda | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial de venda para aplicar o prazo adicional | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da Cidade do cliente | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODGRUPOSCAMPANHA | NUMBER(6,0) | Grupo de clientes da rotina PCSIS3311 | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
