# 📊 Tabela: PCSUPPLICLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(22,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| ENVIARCLIENTSUPPLI | VARCHAR2(1) | Indica se envia o cliente para a suppliercard ou não (S ou N) | OPERACIONAL | — |
| QTDFUNC | VARCHAR2(5) | Quantidade de funcionários | OPERACIONAL | — |
| DTFUNDACAO | DATE | Data de fundação da empresa | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Nome do contato na empresa | OPERACIONAL | — |
| FATURMENSAL | NUMBER(9,2) | Faturamento mensal | OPERACIONAL | — |
| DTPRIMEIRACOMPRA | DATE | Data da primeira compra do cliente | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(4) | Tipo do cliente, conforme cadastro na suppliercard | OPERACIONAL | — |
| EMAILRESPOSTA | VARCHAR2(50) | Email de resposta | OPERACIONAL | — |
| SOCIO | VARCHAR2(40) | Nome de um dos sócios cadastrados na rotina 3312 | OPERACIONAL | — |
| DTENVIOSUPPLI | DATE | Data que o cliente foi enviado para a suppliercard | OPERACIONAL | — |
| DTINCLUSAOSUPPLI | DATE | Data de inclusão do cliente na suppliercard | OPERACIONAL | — |
| DTULTALTER | DATE | Data de última alteração na suppliercard | OPERACIONAL | — |
| DTBLOQUEIOSUPPLI | DATE | Data em que o cliente foi bloqueado na suppliercard | OPERACIONAL | — |
| VLRLLIMITESUGERIDO | NUMBER(9,2) | Valor de sugestão para novo limite | OPERACIONAL | — |
| VLRSALDOABERTOSUPPLI | NUMBER(11,2) | Valor do saldo em aberto na suppliercard | OPERACIONAL | — |
| STATUSSUPPLI | VARCHAR2(25) | "Status do cliente na SupplierCard (0=Ativo, 1=Bloqueado por r. Crédito, 2=Bloqueado por Atraso, 3=Cancelado)" | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(14) | Número do cartão Suppliercard | OPERACIONAL | — |
| OBSRETORNO | VARCHAR2(100) | Observação do retorno da análise de crédito (UPRET) | OPERACIONAL | — |
| DTAPROVACAOCARTAO | DATE | Data de aprovação do cartão | OPERACIONAL | — |
| DTULTALTERCADCLI | DATE | Define a data da ultima alteração no Cadastro do Cliente (302) | OPERACIONAL | — |
| LIMITECREDDISPONSUPPLI | NUMBER(12,2) | Limite de crédito disponivel na suppliercard | OPERACIONAL | — |
| CODMOTIVOREJ | VARCHAR2(3) | Código do motivo de rejeição | OPERACIONAL | — |
| LIMITECOMPRADISPONIVEL | NUMBER(12,2) | Limite de compas disponível | OPERACIONAL | — |
| DIASATRASO | NUMBER(5,0) | Dias de atraso | OPERACIONAL | — |
| CODIGOFILIALWINTHOR | VARCHAR2(2) | Código da filial do winthor | OPERACIONAL | — |
| EMERGENCIAL | VARCHAR2(1) | Limite é emergencial? | OPERACIONAL | — |
| ENVIARCLIENTESUPPLI | VARCHAR2(1) | Indica se envia o cliente para d+cred ou não (S ou N) | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
