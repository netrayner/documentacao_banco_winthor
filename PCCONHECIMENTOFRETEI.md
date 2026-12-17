# 📊 Tabela: PCCONHECIMENTOFRETEI

> **Descrição (Oracle):** Tabela das notas fiscais que compõem os conhecimentos de frete.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSCONHEC | NUMBER(10,0) | Número da transação do conhecimento do frete.  Usado para ligação com o cabeçalho do conhecimento de frete. \|Campo do tipo numérico, de tamanho 10. | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal do conhecimento de frete. \|Campo do tipo numérico, de tamanho 6. | CHAVE PRIMÁRIA (PK) | — |
| NATUREZA | VARCHAR2(40) | Natureza da carga. \|Campo do tipo caracter, de tamanho 40. | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Espécie da nota fiscal do conhecimento. \|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| QTITENS | NUMBER(9,0) | Quantidade de itens da nota fiscal. \|Campo do tipo numérico, de tamanho 9. | OPERACIONAL | — |
| PESO | NUMBER(12,6) | Peso total da Nota Fiscal. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| VOLUME | NUMBER(12,6) | Volume total da Nota Fiscal. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| VLTOTAL | NUMBER(18,6) | Valor total das mercadorias da nota fiscal. \|Campo do tipo numérico, de tamanho 18, com 6 decimais. | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTEMISSAO | DATE | Data de emissão da nota fiscal | OPERACIONAL | — |
| ST | NUMBER(12,2) | Valor do ICMS Subst. Tributária | OPERACIONAL | — |
| TPDOCUMENTO | VARCHAR2(1) | Tipo do Documento | OPERACIONAL | — |
| DESCMERCADORIA | VARCHAR2(30) | Descrição das mercadorias na Nota | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | CFOP da nota | OPERACIONAL | — |
| BCST | NUMBER(14,2) | Valor da Base de Cálculo Substituição Tributária | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Valor do ICMS | OPERACIONAL | — |
| VLBASE | NUMBER(14,2) | Valor da Base de Cálculo do ICMS | OPERACIONAL | — |
| VLFRETE | NUMBER(14,2) | Valor do Frete | OPERACIONAL | — |
| VLSEGURO | NUMBER(14,2) | Valor do Seguro | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(14,2) | Valor de Outras Despesas Acessórias | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Valor de IPI | OPERACIONAL | — |
| TIPOFRETE | NUMBER(1,0) | Tipo do Frete | OPERACIONAL | — |
| NUMDAR | NUMBER(18,0) | Número do DAR-1/AUT | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave de Acesso da DANFE | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave de Acesso da DACTE | OPERACIONAL | — |
| UNIDADECTE | VARCHAR2(2) | Armazena a unidade de medida do CTE | OPERACIONAL | — |
| TIPOMEDIDACTE | VARCHAR2(20) | Armazena o tipo de medida utilizado | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Campo para chave primaria da tabela | CHAVE PRIMÁRIA (PK) | — |
| QTLITRAGEM | NUMBER(12,6) | Quantidade de Litragem | OPERACIONAL | — |
| QTMETROSCUBICOS | NUMBER(12,6) | Quantidade de metros cubicos | OPERACIONAL | — |
| GERARVIAGEM | VARCHAR2(1) | gerar viagem myfrota | OPERACIONAL | — |
| IDMYFROTAVIAGEM | NUMBER | Numero identificador da viagem no myfrota | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | numero da integração com myfrota | OPERACIONAL | — |
| CNPJEMIT | VARCHAR2(18) | Indica o CNPJ do emitente da NF | OPERACIONAL | — |
| UFORIG | VARCHAR2(3) | Indica a UF de origem da NF que está sendo inclusa no Cte | OPERACIONAL | — |
| UFDEST | VARCHAR2(3) | Indica a UF de destino da NF que está sendo inclusa no Cte | OPERACIONAL | — |
| CODMUNINICTE | NUMBER(7,0) | Indica o código do munícipio de inicio da prestação do CTe | OPERACIONAL | — |
| CODMUNFIMCTE | NUMBER(7,0) | Indica o código do munícipio final da prestação do CTe | OPERACIONAL | — |
| CNPJDEST | VARCHAR2(18) | CNPJ do Destinatário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
