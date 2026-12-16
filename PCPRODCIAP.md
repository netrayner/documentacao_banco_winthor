# 📊 Tabela: PCPRODCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Informe o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição do produto | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Informe a embalagem do produto. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Informe o tipo da mercadoria. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Informe a data de exclusão. | OPERACIONAL | — |
| CODLOCALBEM | NUMBER(6,0) | Indica a localização do bem. | OPERACIONAL | — |
| CODGRUPOBEM | NUMBER(6,0) | Indica o grupo do bem. | OPERACIONAL | — |
| CODRESPONSAVELBEM | NUMBER(6,0) | Indica o responsável pelo bem. | OPERACIONAL | — |
| CODSERVICO_LEICOMPLEM | VARCHAR2(10) | Indica o código serviço lei complementar 116/03. | OPERACIONAL | — |
| CODNCM | VARCHAR2(15) | Código NCM | OPERACIONAL | — |
| GTINCODAUXILIAR | VARCHAR2(2) | Tipo do Código de Barras | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Número do Código de Barras | OPERACIONAL | — |
| EXTIPI | VARCHAR2(3) | Código de Exceção do TIPI | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Origem da Mercadoria | OPERACIONAL | — |
| SITTRIBUTIPI | VARCHAR2(2) | Tributação IPI do Produto | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODGENPROCONIMO | NUMBER(2,0) | Código Gênero Produtos Consumo/Imobilizado | OPERACIONAL | — |
| CODANP | VARCHAR2(9) | Código ANP | OPERACIONAL | — |
| SITUACAO | VARCHAR2(10) | Situação do registro do bem imobilizado | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código CEST | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(3) | Origem da mercadoria | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | VARCHAR2(3) | Código Sit Tribut PIS/COFINS | OPERACIONAL | — |
| CODFISCAL | NUMBER(10,0) | CFOP | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Código Sit Tribut | OPERACIONAL | — |
| CONDCMEX | VARCHAR2(20) | Código NCM exceção | OPERACIONAL | — |
| CODFAB | VARCHAR2(30) | Código de Fábrica | OPERACIONAL | — |
| ORIGCSTMERC | VARCHAR2(1) | Origem do CST de ICMS | OPERACIONAL | — |
| CODNCMEX | VARCHAR2(20) | Código NCM Exceção | OPERACIONAL | — |
| GERACREDITOCIAP | VARCHAR2(1) | Gera credito CIAP para opção FR - Frete | OPERACIONAL | — |
| CODAUXILIAREANTRIB | NUMBER(20,0) | GTIN (Global Trade Item Number) da unidade tributável, antigo código EAN ou código de barras (NFe: cEANTrib) | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Indicador de Produção em escala relevante, conforme Cláusula 23 do Convenio ICMS 52/2017: S - Produzido em Escala Relevante / N - Produzido em Escala NÃO Relevante  (NFe: indEscala) | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(14) | CNPJ do Fabricante da Mercadoria, obrigatório para produto em escala NÃO relevante (NFe: CNPJFab) | OPERACIONAL | — |
| RAZAOSOCIALFABRICANTE | VARCHAR2(60) | RAZAO SOCIAL do Fabricante da Mercadoria, obrigatório para produto em escala NÃO relevante | OPERACIONAL | — |
| DESCANP | VARCHAR2(95) | Descrição do produto conforme ANP | OPERACIONAL | — |
| CONTROLAESTOQUE | VARCHAR2(1) | Indica se o produto usa controle de estoque, porém apenas quanto o tipo do produto é de Consumo Interno | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta de despesa do produto | OPERACIONAL | — |
| CODPRODREVENDA | NUMBER(9,0) | Código do produto para revenda | OPERACIONAL | — |
| NATCREDITO | VARCHAR2(2) | Natureza da base de cálculo do crédito | OPERACIONAL | — |
| PGLP | NUMBER(7,4) | Percentual GLP derivado de petróleo | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Percentual Gás natural nacional | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Percentual gás natural importado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
