# 📊 Tabela: PCCONHECIMENTOFRETEC

> **Descrição (Oracle):** Tabela do cabeçalho dos conhecimentos de frete gerados.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSCONHEC | NUMBER(10,0) | Número da transação do conhecimento do frete. Número sequencial, buscado do cadastro de filial. \|Campo do tipo numérico, de tamanho 10. | CHAVE PRIMÁRIA (PK) | — |
| NUMCONHEC | NUMBER(10,0) | Número do conhecimento de frete. Número sequencial, buscado do cadastro de filial. \|Campo do tipo numérico, de tamanho 6. | OPERACIONAL | — |
| NUMORDEMCOLETA | NUMBER(8,0) | Número da Ordem de coleta. Número sequencial, buscado do cadastro de filial. \|Campo do tipo numérico, de tamanho 8. | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão do conhecimento. \|Campo do tipo data | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. \|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| SERIE | VARCHAR2(2) | Série do Conhecinento. \|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Espécie da Carga. \|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código fiscal do conhecimento. \|Campo do tipo numérico, de tamanho 8. | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(3) | Tipo de frete CIF (pago pelo remetente) ou FOB (pago pelo destinatário). \|Campo do tipo caracter, de tamanho 3. | OPERACIONAL | — |
| CODREMETENTE | NUMBER(9,0) | Código do remetente do conhecimento de frete. \|Campo do tipo numérico, de tamanho 9. | OPERACIONAL | — |
| CODDESTINATARIO | NUMBER(9,0) | Código do destinatário do conhecimento de frete. \|Campo do tipo numérico, de tamanho 9. | OPERACIONAL | — |
| CODCONSIGNATARIO | NUMBER(9,0) | Código do consignatário do conhecimento de frete (transportadora). \|Campo do tipo numérico, de tamanho 9. | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Código do veículo do conhecimento de frete. \|Campo do tipo numérico, de tamanho 4. | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista do conhecimento de frete. \|Campo do tipo numérico, de tamanho 8. | OPERACIONAL | — |
| CODFRETE | NUMBER(6,0) | Código do frete (rota de entrega) do conhecimento de frete. \|Campo do tipo numérico, de tamanho 6. | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação para emitir no conhecimento de frete. \|Campo do tipo caracter, de tamanho 100. | OPERACIONAL | — |
| VLSECCAT | NUMBER(18,6) | Valor de despesa com escolta. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLDESPACHO | NUMBER(18,6) | Valor de despesa de despacho. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLLTR | NUMBER(18,6) | Valor de despesa de LTR. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Valor de despesa do pedágio. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor de despesa de seguro da carga. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLOUTROS | NUMBER(18,6) | Valor de despesa de outras despesas. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Valor de base de ICMS. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Valor dp percentual de ICMS. \|Campo do tipo numérico, de tamanho 10, com 2 decimais. | OPERACIONAL | — |
| VLTOTALCONHEC | NUMBER(18,6) | Valor do conhecimento de frete. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| DTFATURAMENTO | DATE | Data de faturamento do conhecimento. \|Campo do tipo data. | OPERACIONAL | — |
| PESOTOTAL | NUMBER(18,6) | Peso total do conhecimento. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VOLUMETOTAL | NUMBER(18,6) | Volume total do conhecimento. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do frete. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data e hora de exclusão do conhecimento. \|Campo do tipo data. | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(6,0) | Código do funcionário que realizou a exclusão do conhecimento.\|Campo do tipo numérico, de tamanho 6. | OPERACIONAL | — |
| DTFATUR | DATE | Data e hora de faturamento do conhecimento. \|Campo do tipo data. | OPERACIONAL | — |
| CODFUNCFATUR | NUMBER(6,0) | Código do funcionário que realizou o faturamento do conhecimento.\|Campo do tipo numérico, de tamanho 6. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
