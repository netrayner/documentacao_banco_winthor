# 📊 Tabela: PCEDITAIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEDITAL | NUMBER(9,0) | Código edital. | CHAVE PRIMÁRIA (PK) | — |
| CODBANCO | NUMBER(4,0) | Código banco. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código cliente. | OPERACIONAL | — |
| CONDICOES_PAGAMENTO | VARCHAR2(50) | Condições do pagamento. | OPERACIONAL | — |
| DATA_ABERTURA_LICITACAO | DATE | Data da abertura da licitação. | OPERACIONAL | — |
| DATA_ENTREGA_ENVELOPES | DATE | Data da entrega dos envelopes. | OPERACIONAL | — |
| DECIMAIS | NUMBER(1,0) | Decimais. | OPERACIONAL | — |
| DECLARACAO_CREDENCIAMENTO | CHAR(1) | Declaração do credenciamento. | OPERACIONAL | — |
| DECLARACAO_HABILITACAO | CHAR(1) | Declaração da habilitação. | OPERACIONAL | — |
| DECLARACAO_INEXISTENCIA | CHAR(1) | Declaração da inexistencia. | OPERACIONAL | — |
| DECLARACAO_MENORES | CHAR(1) | Declaração dos menores. | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Código atividade. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial. | OPERACIONAL | — |
| HORA_ABERTURA_LICITACAO | DATE | Hora da abertura da Licitacao. | OPERACIONAL | — |
| HORA_ENTREGA_ENVELOPES | DATE | Hora da entrega dos envelopes. | OPERACIONAL | — |
| CODMODALIDADE | NUMBER(4,0) | Código modalidade. | OPERACIONAL | — |
| NUMERO_CONTA | VARCHAR2(20) | Numero da conta. | OPERACIONAL | — |
| NUMERO_EMPENHO | VARCHAR2(20) | Numero do empenho. | OPERACIONAL | — |
| NUMERO_LICITACAO | VARCHAR2(20) | Numero licitacao. | OPERACIONAL | — |
| NUMERO_PROCESSO | VARCHAR2(20) | Numero processo. | OPERACIONAL | — |
| OBJETO | VARCHAR2(255) | Obejto. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação. | OPERACIONAL | — |
| OBSERVACAO_EMPENHO | VARCHAR2(100) | Observação do empenho. | OPERACIONAL | — |
| OBSERVACAO_MAPA_PRECOS | VARCHAR2(100) | Observação mapa dos preços. | OPERACIONAL | — |
| OBSERVACAO_PROPOSTA | VARCHAR2(100) | Observação da proposta. | OPERACIONAL | — |
| PERCENTUAL_ACRESCIMO | NUMBER(10,4) | Percentual de acrescimo. | OPERACIONAL | — |
| PERCENTUAL_DECRESCIMO | NUMBER(10,4) | Percentual de decrescimo. | OPERACIONAL | — |
| PRAZO_ENTREGA | VARCHAR2(50) | Prazo de entrega. | OPERACIONAL | — |
| PROPOSTA_ICMS | CHAR(1) | Proposta de ICMS. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula. | OPERACIONAL | — |
| STATUS | CHAR(2) | Status. | OPERACIONAL | — |
| STATUS_CLIENTE | CHAR(1) | Status do cliente. | OPERACIONAL | — |
| TIPO_PROPOSTA | CHAR(2) | Tipo da proposta. | OPERACIONAL | — |
| VALIDADE_PRODUTOS | VARCHAR2(50) | Validade dos produtos. | OPERACIONAL | — |
| VALIDADE_PROPOSTA | VARCHAR2(50) | Validade da proposta. | OPERACIONAL | — |
| VALOR_ICMS | NUMBER(10,4) | Valor do ICMS. | OPERACIONAL | — |
| VERIFICAR_CERTIFICADO | CHAR(1) | Verifica certificado. | OPERACIONAL | — |
| VERIFICAR_REGISTRO | CHAR(1) | Verifica registro. | OPERACIONAL | — |
| VIGENCIA | VARCHAR2(30) | Vigencia. | OPERACIONAL | — |
| DATA_VENCIMENTO | DATE | Data de Vencimento do contrato vinculado ao edital | OPERACIONAL | — |
| CONTRATO | VARCHAR2(20) | Contrato vinculado ao Edital | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
