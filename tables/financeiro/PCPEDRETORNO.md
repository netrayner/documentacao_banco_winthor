# 📊 Tabela: PCPEDRETORNO

> **Descrição (Oracle):** Pedidos de Operador Logístico e Eletrônicos para geração de retorno de faltas e espelho de nota fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do Pedido do RCA | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do Usuário | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | CGC Cliente | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Data da Abertura do Pedido do Palm | CHAVE PRIMÁRIA (PK) | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data da Importação do Arquivo | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número do Pedido do Cliente | OPERACIONAL | — |
| NUMPEDVAN | VARCHAR2(15) | Número do Pedido da VAN | OPERACIONAL | — |
| ARQUIVOPED | VARCHAR2(200) | Nome do Arquivo de Pedidos recebido | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial de Faturamento | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da Transação de Venda | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota Fiscal | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Série da Nota Fiscal | OPERACIONAL | — |
| DTSAIDA | DATE | Data Saída da Nota Fiscal | OPERACIONAL | — |
| GEROURET | VARCHAR2(1) | Identificador de geração do Retorno | OPERACIONAL | — |
| DTGERRET | DATE | Data de geração do Retorno | OPERACIONAL | — |
| ARQUIVORET | VARCHAR2(200) | Nome do Arquivo de Retorno | OPERACIONAL | — |
| GEROUNOT | VARCHAR2(1) | Identificador de geração do Espelho da NF | OPERACIONAL | — |
| DTGERNOT | DATE | Data de geração do Espelho da NF | OPERACIONAL | — |
| ARQUIVONOT | VARCHAR2(200) | Nome do Arquivo de Espelho da NF | OPERACIONAL | — |
| TIPOMSGRET | VARCHAR2(1) | Tipo de Mensagem do Motivo de Não Atendimento no Retorno (Código ou Descrição) | OPERACIONAL | — |
| TIPOPRAZO | VARCHAR2(1) | Tipo de Prazo do Pedido (V - À Vista; P - A Prazo; D - Prazo Determinado) | OPERACIONAL | — |
| PRAZO | NUMBER(3,0) | Quantidade de Dias de Prazo | OPERACIONAL | — |
| APONTADORCONDICAO | VARCHAR2(20) | Apontador da Condição de Venda | OPERACIONAL | — |
| CODIGOPROJETO | VARCHAR2(15) | Código do Projeto OL | OPERACIONAL | — |
| TIPOVALIDADESCEDIMAIOR | VARCHAR2(1) | Tipo de Validação do Desconto EDI a Maior (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDADESCEDIMENOR | VARCHAR2(1) | Tipo de Validação do Desconto EDI a Menor (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDAPRECOEDIMAIOR | VARCHAR2(1) | Tipo de Validação doPreço EDI a Maior (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDAPRECOEDIMENOR | VARCHAR2(1) | Tipo de Validação do Preço EDI a Menor (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Código da Condição de Venda | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do Pedido | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo de Força de Vendas (FV - Palm; OL - Operador Logístico; PE - Pedido Eletrônico) | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(2) | Código Interno OL | OPERACIONAL | — |
| VLLIMITECREDCLI | NUMBER(18,6) | Valor do Limite de Crédito | OPERACIONAL | — |
| CODPRAZO | VARCHAR2(20) | Código Prazo | OPERACIONAL | — |
| NUMQUEBRA | NUMBER(4,0) | Número da Quebra | OPERACIONAL | — |
| GEROUDEV | VARCHAR2(1) | Gerou Arquivo de Devolução [S-Sim; N-Não] | OPERACIONAL | — |
| DTGERDEV | DATE | Data de Geração do Arquivo de Devolução | OPERACIONAL | — |
| ARQUIVODEV | VARCHAR2(200) | Nome do Arquivo de Devolução | OPERACIONAL | — |
| VERSAO | VARCHAR2(5) | Versão | OPERACIONAL | — |
| TPOPEREDI | VARCHAR2(1) | Tipo Operação EDI | OPERACIONAL | — |
| TPVENEDI | VARCHAR2(2) | Tipo Venda EDI | OPERACIONAL | — |
| IDCANPEDAPI | VARCHAR2(100) | ID do Cancelamento do Pedido na API | OPERACIONAL | — |
| GEROUNFCAN | VARCHAR2(1) | Gerou Arquivo de Nota Fiscal Cancelada | OPERACIONAL | — |
| DTGERNFCAN | DATE | Data de Geração do Arquivo de Nota Fiscal Cancelada | OPERACIONAL | — |
| ARQUIVONFCAN | VARCHAR2(200) | Nome do Arquivo gerado da Nota Fiscal Cancelada | OPERACIONAL | — |
| DTINCLUSAOPEDOPERLOG | DATE | Data Inclusão Pedido Operador Logistico | OPERACIONAL | — |
| CODVENDEDORPEDOL | VARCHAR2(10) | Código Vendedor | OPERACIONAL | — |
| EANFORNECEDOR | NUMBER(13,0) | Ean Fornecedor | OPERACIONAL | — |
| CODIGOCAMPANHA | VARCHAR2(20) | Código Campanha | OPERACIONAL | — |
| FATURAMENTOINTEGRAL | VARCHAR2(1) | Faturamento Integral | OPERACIONAL | — |
| CODCLILEGADO | VARCHAR2(20) | Código Cliente Legado | OPERACIONAL | — |
| CODFORNECLEGADO | VARCHAR2(20) | Código Fornecedor Legado | OPERACIONAL | — |
| ARQUIVOORD | VARCHAR2(200) | Arquivo Ord | OPERACIONAL | — |
| STATUSORD | VARCHAR2(2) | Status Ord | OPERACIONAL | — |
| DESCSTATUSORD | VARCHAR2(100) | Descrição Status | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
