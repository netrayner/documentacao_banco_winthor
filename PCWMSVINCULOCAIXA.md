# 📊 Tabela: PCWMSVINCULOCAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial que esta sendo feita a conferencia | OPERACIONAL | — |
| CODCAIXA | NUMBER(8,0) | Codigo da caixa que vai ser vinculada | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Numero da OS que vai ser vinculada | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Indica o numero transacao WMS | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o numero do pedido | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Indica o numero do carregamento | OPERACIONAL | — |
| DATAVINCULO | TIMESTAMP(3) | Data da associacao da caixa | OPERACIONAL | — |
| DTESTORNO | TIMESTAMP(6) | Data do estorno | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do conferente | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuario que esta fazendo a conferencia | OPERACIONAL | — |
| CODROTINA | NUMBER(10,0) | Codigo da rotina que esta sendo realizada a conferencia | OPERACIONAL | — |
| DTEMBARQUE | TIMESTAMP(6) | Data do embarque | OPERACIONAL | — |
| EMBARCADO | VARCHAR2(1) | Se a caixa foi embarca Sim ou Nao | OPERACIONAL | — |
| RETORNADO | VARCHAR2(1) | Se a caixa foi retornada Sim ou Nao indicando que a caixa foi devolvida no retorno do motorista. | OPERACIONAL | — |
| MATRICULARETORNO | NUMBER(8,0) | Matrícula do usuário que realizou o retorno da caixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
