# 📊 Tabela: PCCONTRATO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTRATO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCONTRATO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| ESPECIFICACAO | VARCHAR2(300) | Sem descrição | OPERACIONAL | — |
| DESCPRODUTOS | VARCHAR2(300) | Sem descrição | OPERACIONAL | — |
| PRAZOENTREGA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCOC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| SUREG | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| QTCONTRATO | NUMBER(26,6) | Sem descrição | OPERACIONAL | — |
| DTCONTRATO | DATE | Sem descrição | OPERACIONAL | — |
| NUMEDITAL | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão do contrato. | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(6,0) | código do funcionário que realizou a exclusão do contrato. | OPERACIONAL | — |
| CLIENTEPRINCIPAL | VARCHAR2(1) | Código do cliente principal de uma rede de clientes. Na digitação do pedido caso este campo esteja como [S], será verificado se o cliente informado ou o seu cliente principal é o mesmo informado no contrato. | OPERACIONAL | — |
| CONSISTIRDADOSNAVENDA | VARCHAR2(1) | Verificar se os dados do Contrato será concistido na venda. | OPERACIONAL | — |
| DTVENCIMENTO | DATE | Data de vencimento do contrato. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | RCA do contrato. | OPERACIONAL | — |
| TIPOACORDO | VARCHAR2(1) | Tipo de Acordo de Preço | OPERACIONAL | — |
| DTINICIO | DATE | Data de início de vigência | OPERACIONAL | — |
| DTTERMINO | DATE | Data de término de vigência | OPERACIONAL | — |
| DTLIMITEFAT | DATE | Data Limite para Faturamento | OPERACIONAL | — |
| CODPLPAG | NUMBER(6,0) | Plano de Pagamento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do Acordo de Preço | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(6,0) | Código funcionário que incluiu o contrato | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
