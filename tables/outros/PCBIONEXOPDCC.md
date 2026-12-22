# 📊 Tabela: PCBIONEXOPDCC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_PDC | NUMBER(10,0) | Número da cotação | CHAVE PRIMÁRIA (PK) | — |
| TITULO_PDC | VARCHAR2(100) | Título da cotação | OPERACIONAL | — |
| DATA_VENCIMENTO | DATE | Data de vencimento | OPERACIONAL | — |
| HORA_VENCIMENTO | DATE | hora de vencimento | OPERACIONAL | — |
| NOME_HOSPITAL | VARCHAR2(100) | Nome do cliente | OPERACIONAL | — |
| CNPJ_HOSPITAL | VARCHAR2(20) | CNPJ do cliente | OPERACIONAL | — |
| CONTATO | VARCHAR2(100) | Contato do cliente | OPERACIONAL | — |
| ID_FORMA_PAGAMENTO | NUMBER(10,0) | Código da forma de pagamento | OPERACIONAL | — |
| FORMA_PAGAMENTO | VARCHAR2(100) | Descrição da forma de pagamento | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação da cotação | OPERACIONAL | — |
| TERMO | VARCHAR2(200) | Termo da cotação | OPERACIONAL | — |
| TERMO_CONDICOES | VARCHAR2(4000) | Condições do termo da cotação | OPERACIONAL | — |
| ENDERECO_ENTREGA | VARCHAR2(150) | Endereço de entrega | OPERACIONAL | — |
| FATURAMENTO_MINIMO_ENV | NUMBER(12,6) | Valor do faturamento mínimo | OPERACIONAL | — |
| PRAZO_ENTREGA_ENV | NUMBER(3,0) | Prazo de entrega | OPERACIONAL | — |
| VALIDADE_PROPOSTA_ENV | DATE | Data de validade da proposta | OPERACIONAL | — |
| ID_FORMA_PAGAMENTO_ENV | NUMBER(10,0) | Identificação da forma de pagamento | OPERACIONAL | — |
| FRETE_ENV | VARCHAR2(3) | Frete | OPERACIONAL | — |
| OBSERVACOES_ENV | VARCHAR2(3000) | Observações da cotação | OPERACIONAL | — |
| MSGULT_ENV | VARCHAR2(4000) | Última mensagem enviava | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data de importação | OPERACIONAL | — |
| DTCONFIRMACAO | DATE | Data de confirmação | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do usuário | OPERACIONAL | — |
| UF | VARCHAR2(2) | Unidade Federativa | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido da cotação | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do pedido | OPERACIONAL | — |
| DTENTREGA | DATE | Data de entrega | OPERACIONAL | — |
| OBSENTREGA1 | VARCHAR2(75) | Observação de entrega | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Observação de entrega | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Observação de entrega | OPERACIONAL | — |
| OBSENTREGA4 | VARCHAR2(75) | Observação de entrega | OPERACIONAL | — |
| DATACANCELRESPOSTA | DATE | Cancelamento de resposta de cotação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
