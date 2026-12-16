# 📊 Tabela: PCCODIGOBENEFICIOFISCALVINCULO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOTRIBUTACAOENTRADA | VARCHAR2(1) | Tipo de tributação determinado na 132, parametro 1533 - Tipo Tributação de Entrada | OPERACIONAL | — |
| NATUREZAVINCULO | VARCHAR2(1) | Identifica a natureza do vinculo S = Saída, E = Entrada | OPERACIONAL | — |
| TIPOCLIENTEFORNEC | VARCHAR2(10) | Identifica o tipo do cliente para Saída e o tipo do Fornecedor para Entrada. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Identifica o código da filial de destino - Utilizado para o tipo de tributação (NCM / Figura Tributaria e  Produto / figura tributária) | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Identificação do código do produto | OPERACIONAL | — |
| CODIGOBENEFICIO | VARCHAR2(10) | Identificação do código do benefício fiscal | OPERACIONAL | — |
| FIGURATRIBUTARIA | NUMBER(8,0) | Identificação da figura tributária | OPERACIONAL | — |
| UFORIGEM | VARCHAR2(2) | Identificação da uf de origem | OPERACIONAL | — |
| UFDESTINO | VARCHAR2(2) | identificação da uf de destino | OPERACIONAL | — |
| NCM | VARCHAR2(20) | Identificação do NCM | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal de Operação e Prestaçáo | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária do ICMS | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código de beneficio fiscal complementar | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração do registro | OPERACIONAL | — |
| CBENEFRBC | VARCHAR2(10) | Código de Benefício Fiscal RBC | OPERACIONAL | — |
| DTVIGENCIAINI | DATE | Data inicial de vigência | OPERACIONAL | — |
| DTVIGENCIAFIM | DATE | Data final da Vigência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
