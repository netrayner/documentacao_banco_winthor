# 📊 Tabela: PCMOVTRANSF

> **Descrição (Oracle):** Tabela responsável por armazenar as informações de vinculo para transferência

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial do registro | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Numero do Pedido | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero Transação de Venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero Transação de Entrada | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Numero do Carregamento | OPERACIONAL | — |
| ROTINAGERADORA | VARCHAR2(48) | Rotina geradora | OPERACIONAL | — |
| ROTINAULTALT | VARCHAR2(48) | Rotina Ultima Alteração | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do Usuário | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Codigo da Filial Retira | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Codigo da Filial NF | OPERACIONAL | — |
| VERSAOSERVICO | VARCHAR2(48) | Versão do Serviço | OPERACIONAL | — |
| DTCANCELAMENTO | DATE | Data do Cancelamento | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(100) | Tipo da Operação de Transferência | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número de Transação | OPERACIONAL | — |
| NUMTRANSACAOORIGEM | NUMBER(10,0) | Número de Transação de Origem | OPERACIONAL | — |
| CODFILIALORIGEM | VARCHAR2(2) | Código Filial de Origem | OPERACIONAL | — |
| NUMTRANSACAOREFERENCIA | NUMBER(10,0) | Número de Transação de Referência | OPERACIONAL | — |
| TIPOOPERACAOREFERENCIA | VARCHAR2(100) | Tipo de Operação De Refeência | OPERACIONAL | — |
| DTDEVOLUCAO | DATE | Data de Devolução da Transferência | OPERACIONAL | — |
| NUMTRANSACAOCONTRAPARTIDA | NUMBER(10,0) | Numero Transação de Contrapartida na Devolução | OPERACIONAL | — |
| TIPOOPERACAOCONTRAPARTIDA | VARCHAR2(100) | Tipo Operação Contrapartida | OPERACIONAL | — |
| NUMTRANSACAODEVOLUCAOCANC | NUMBER(10,0) | Numero Transação de Devolução Cancelada | OPERACIONAL | — |
| TIPOOPERACAODEVOLUCAOCANC | VARCHAR2(100) | Tipo Operação Devolução Cancelada | OPERACIONAL | — |
| SITUACAOGERACAONF | VARCHAR2(100) | Situação de Geração de Nota Fiscal | OPERACIONAL | — |
| SITUACAOPROCESSAMENTO | VARCHAR2(1) | Situação Processamento da Nota de Transferência | OPERACIONAL | — |
| TENTATIVAGERACAO | NUMBER(4,0) | Nro Tentativa de Gerar Nota Fiscal | OPERACIONAL | — |
| TENTATIVAENTRADA | NUMBER(4,0) | Nro Tentativa de Realizar Entrada | OPERACIONAL | — |
| DATAHORATENTATIVAGERACAO | DATE | Data e Hora da Última Tentativa de Gerar a Nota | OPERACIONAL | — |
| DATAHORATENTATIVAENTRADA | DATE | Data e Hora da Última Tentativa de Realizar a Entrada | OPERACIONAL | — |
| SITUACAOCANCELAMENTONF | VARCHAR2(100) | Situação Cancelamento Nota Fiscal | OPERACIONAL | — |
| TENTATIVACANCELAMENTO | NUMBER(4,0) | Nro Tentativa de Cancelar Nota Fiscal | OPERACIONAL | — |
| DATAHORATENTATIVACANCELAR | DATE | Data e Hora da Última Tentativa de Cancelar | OPERACIONAL | — |
| MOTIVOCANCELAMENTO | VARCHAR2(120) | Motivo de Cancelamento | OPERACIONAL | — |
| MATRICULACANCELAMENTO | NUMBER(8,0) | Matrículo Usuário Cancelamento | OPERACIONAL | — |
| DATAHORAPROCESSAMENTO | DATE | Data Hora Processamento Nota | OPERACIONAL | — |
| NUMTRANSACAOPRINCIPAL | NUMBER(10,0) | Transação Principal na Quebra de Nota de Transferência | OPERACIONAL | — |
| TIPOOPERACAOPRINCIPAL | VARCHAR2(100) | Tipo da Transação Principal na Quebra de Nota de Transferência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
