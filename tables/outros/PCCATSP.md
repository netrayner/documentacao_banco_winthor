# 📊 Tabela: PCCATSP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Sequência geral da tabela PCCATSP | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(1) | Tipo de documento (E = ENTRADA; S = SAÍDA; L = SALDO) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial (Empresa selecionada) | OPERACIONAL | — |
| DATADOC | DATE | Data do documento de entrada ou saída | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código do produto | OPERACIONAL | — |
| CODPARTICIPANTE | NUMBER(10,0) | Código de fornecedor ou cliente | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Consumidor Final ("S" sim e "N" não) | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Órgão Público ("S" sim e "N" não) | OPERACIONAL | — |
| PERCALIQVIGINT | NUMBER(20,6) | Alíquota Vigente no cadastro do produto | OPERACIONAL | — |
| CAMPO01 | NUMBER(10,0) | Número de Ordem (Sequência de impressão do relatório/arquivo) | OPERACIONAL | — |
| CAMPO02 | DATE | Data (Data da entrada ou Saída) | OPERACIONAL | — |
| CAMPO03 | VARCHAR2(44) | Chave do Documento Fiscal Eletrônico | OPERACIONAL | — |
| CAMPO04 | VARCHAR2(50) | Número de Série de Fabricação do ECF | OPERACIONAL | — |
| CAMPO05 | VARCHAR2(10) | Tipo do Documento (Descrição "Entrada" ou "Saída") | OPERACIONAL | — |
| CAMPO06 | VARCHAR2(5) | Série do Documento | OPERACIONAL | — |
| CAMPO07 | NUMBER(10,0) | Número do Documento | OPERACIONAL | — |
| CAMPO08 | NUMBER(10,0) | Código do Remetente ou Destinatário | OPERACIONAL | — |
| CAMPO09 | NUMBER(8,0) | CFOP (Código Fiscal Operações/Prestações) | OPERACIONAL | — |
| CAMPO10 | NUMBER(10,0) | Número do Item no Documento | OPERACIONAL | — |
| CAMPO11 | NUMBER(20,6) | Quantidade (Entradas) | OPERACIONAL | — |
| CAMPO12 | NUMBER(20,6) | Valor Total do ICMS Suportado na Retenção ou Antecipação por ST (Entradas) | OPERACIONAL | — |
| CAMPO13 | NUMBER(20,6) | Quantidade (Saídas) | OPERACIONAL | — |
| CAMPO14 | NUMBER(20,6) | Valor Unitário do ICMS Suportado (Saídas) | OPERACIONAL | — |
| CAMPO15 | NUMBER(20,6) | Saída a Consumidor ou Usuário Final - Código Enquadramento Legal = 1 (Saídas) | OPERACIONAL | — |
| CAMPO16 | NUMBER(20,6) | Fato Gerador Não Realizado - Código Enquadramento Legal = 2 (Saídas) | OPERACIONAL | — |
| CAMPO17 | NUMBER(20,6) | Saída ou Saída Subsequente com Isenção ou Não Incidência - Código Enquadramento Legal = 3 (Saídas) | OPERACIONAL | — |
| CAMPO18 | NUMBER(20,6) | Saída para Outro Estado - Código Enquadramento Legal = 4 (Saídas) | OPERACIONAL | — |
| CAMPO19 | NUMBER(20,6) | Saída para Comercialização Subsequente (Demais Saídas) - Código Enquadramento Legal = 0 (Saídas) | OPERACIONAL | — |
| CAMPO20 | NUMBER(20,6) | ICMS Efetivo na Saída: a Consumidor ou Usuário Final ou no caso de Saída Subsequente com Isenção ou Não Incidência (Saídas) | OPERACIONAL | — |
| CAMPO21 | NUMBER(20,6) | ICMS Efetivo da Entrada, nas Demais Hipóteses (Saídas) | OPERACIONAL | — |
| CAMPO22 | NUMBER(20,6) | Quantidade (Saldo) | OPERACIONAL | — |
| CAMPO23 | NUMBER(20,6) | Valor Unitário do Saldo (Saldo) | OPERACIONAL | — |
| CAMPO24 | NUMBER(20,6) | Valor Total do Saldo (Saldo) | OPERACIONAL | — |
| CAMPO25 | NUMBER(20,6) | Valor do Ressarcimento (Apuração) | OPERACIONAL | — |
| CAMPO26 | NUMBER(20,6) | Valor do Complemento (Apuração) | OPERACIONAL | — |
| CAMPO27 | NUMBER(20,6) | ICMS - Crédito da Operação Própria (artigo 271 do RICMS) (Apuração) | OPERACIONAL | — |
| SOMARQUANTENTRADA | VARCHAR2(1) | Soma Quantidade de Entrada no Saldo | OPERACIONAL | — |
| DATAPERIODO | DATE | Data do Período de Geração | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código de Operação de Entrada/Saída | OPERACIONAL | — |
| QTCONTENT | NUMBER(20,6) | Quantidade de entrada | OPERACIONAL | — |
| QTCONTMOVSAI | NUMBER(20,6) | Quantidade de Saída vinculada a entrada | OPERACIONAL | — |
| QTCONTSAI | NUMBER(20,6) | Quantidade de Saída | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
