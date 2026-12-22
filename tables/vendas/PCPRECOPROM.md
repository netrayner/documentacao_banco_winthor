# 📊 Tabela: PCPRECOPROM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRECOFIXO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODPLPAGMAX | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTINICIOVIGENCIA | DATE | Sem descrição | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPRECOPROM | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| FRENTECX | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONSIDERACALCGIRO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UTILIZAPRECOFIXOREDE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UTILIZAPRECOFIXOFAMILIA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| APENASPLPAGMAX | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ENVIAFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o número do lote. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Indica o código auxiliar da embalagem. | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Indica a origem do pedido. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Indica o código do ramo de atividade. | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Código da rede. | OPERACIONAL | — |
| APLICADESCONTOSIMPLES | VARCHAR2(1) | Aplica desconto do simples nacional no momento da venda. | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe de venda | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo força de vendas | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Condição de venda | OPERACIONAL | — |
| AGREGARST | VARCHAR2(1) | Informa se  o valor de ST gerado no campo VLST está agregado ao preço fixo do produto | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor de ST que agregado ao preço fixo | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera politica no calculo do giro (medicamentos) | OPERACIONAL | — |
| ACEITAACRESCIMOPRECOFIXO | VARCHAR2(1) | Aceita Acrescimo preço fixo | OPERACIONAL | — |
| ACEITADESCPRECOFIXO | VARCHAR2(1) | Aceita Desconto preço fixo | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONSIDERAPRECOSEMIMPOSTO | VARCHAR2(1) | Considera o preço fixo sem imposto. | OPERACIONAL | — |
| REPLIFTCONV | VARCHAR2(1) | Replicou considerando fator de conversão | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual custeado pelo fornecedor | OPERACIONAL | — |
| CODGRUPOCLI | NUMBER(6,0) | Codigo do grupo de cliente | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| PRIORITARIA | VARCHAR2(1) | Indica se esta politica de preço fixo é prioritária. Caso exista mais de uma prioritária definida como prioritária sistema irá pegar a de menor valor | OPERACIONAL | — |
| VALIDOTODASEMBALAGENS | VARCHAR2(1) | Indica se Politica de preço é valida para todas as embalagens do produtos com preço fixo cadastrado. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Descrição da Política de Preço Fixo | OPERACIONAL | — |
| DATAALTERACAO | DATE | Data de última alteração do registro, utilizada por integrações; | OPERACIONAL | — |
| CODDESCRICAO | NUMBER(6,0) | Código da descrição PCDESCRDESCONTO | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data da ultima alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
