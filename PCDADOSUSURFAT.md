# 📊 Tabela: PCDADOSUSURFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMDOC | NUMBER(10,0) | Número do Documento | CHAVE PRIMÁRIA (PK) | — |
| TIPODOC | VARCHAR2(1) | Tipo do Documento | CHAVE PRIMÁRIA (PK) | — |
| CODMOTORISTA | NUMBER(10,0) | Código do Motorista | OPERACIONAL | — |
| CODVEICULO | NUMBER(10,0) | Código do Veículo | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de Cobrança | OPERACIONAL | — |
| CODTRANSP | NUMBER(10,0) | Código da Transportadora | OPERACIONAL | — |
| CODTRANSPREDESPACHO | NUMBER(10,0) | Código da Transportadora de Despacho | OPERACIONAL | — |
| CODCONFERENTE | NUMBER(10,0) | Código do Conferente | OPERACIONAL | — |
| GERARVALE | VARCHAR2(1) | Se é para gerar vale, 'S', Se não 'N' | OPERACIONAL | — |
| PERCVALE | NUMBER(5,2) | Percentual do Vale do Motorista | OPERACIONAL | — |
| CODHISTVALE | NUMBER(10,0) | Código do Histórico do Vale do Motorista | OPERACIONAL | — |
| NUMCAIXAVALE | NUMBER(10,0) | Número do Caixa do Vale do Motorista | OPERACIONAL | — |
| GERARNFTRANSFST | VARCHAR2(1) | Se for gerar Nota fiscal de transferencia ST, 'S'. Se não, 'N' | OPERACIONAL | — |
| FRETEDESPACHOVIRTUAL | VARCHAR2(1) | Se tiver frete Despacho da Filial Virtual, 'S'. Se não 'N' | OPERACIONAL | — |
| FRETEREDESPACHOVIRTUAL | VARCHAR2(1) | Se tiver Frete Redespacho da Filial Virtual, 'S'. Se não, 'N' | OPERACIONAL | — |
| CODTRANSPFILIALVIRTUAL | NUMBER(10,0) | Código da Transportadora da Filial Virtual | OPERACIONAL | — |
| CODVEICULOFILIALVIRTUAL | NUMBER(10,0) | Código do Veículo da Filial Virtual | OPERACIONAL | — |
| CODCARRETA | NUMBER(10,0) | Código da Carreta | OPERACIONAL | — |
| CODCARRETA2FILIALVIRTUAL | NUMBER(22,0) | Código da Carreta 2 Filial Virtual | OPERACIONAL | — |
| CODCARRETA1FILIALVIRTUAL | NUMBER(22,0) | Código da Carreta 1 Filial Virtual | OPERACIONAL | — |
| DATAENTREGA | DATE | Data da Entrega | OPERACIONAL | — |
| MATRICULAFATURISTA | NUMBER(22,0) | Matricula do Faturista | OPERACIONAL | — |
| DATASAIDA | DATE | Data de Saida | OPERACIONAL | — |
| PODEFATURARAUTOMATIC | VARCHAR2(1) | Faturar carregamento/pedido automaticamento ao fim do processo de transferência | OPERACIONAL | — |
| CODCOBVIRTUAL | VARCHAR2(4) | Código de Cobrança Transferência Virtual | OPERACIONAL | — |
| SITUACAOFATURAMENTO | NUMBER(10,0) | Situação do Processamento de Faturamento | OPERACIONAL | — |
| DATAHORAPROCESSAMENTO | DATE | Data e Hora Do Último Processamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
