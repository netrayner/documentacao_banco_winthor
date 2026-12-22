# 📊 Tabela: PCTRIBUTACAO_EXCECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO_TRIBUTACAO | NUMBER(10,0) | Código da tributação que vem da tabela PCTRIBUTACAO | OPERACIONAL | — |
| TIPO_EMPRESA | VARCHAR2(4) | Define o tipo de operação das empresas conforme cadastro na 302 | OPERACIONAL | — |
| TIPO_PESSOA | VARCHAR2(1) | Define se é pessoa física F ou jurídica J | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Define se é do tipo contribuinte Sim (S) ou Não (N) | OPERACIONAL | — |
| CONSUMIDOR_FINAL | VARCHAR2(1) | Define se é consumidor final Sim (S) ou Não (N) | OPERACIONAL | — |
| ORGAO_PUBLICO | VARCHAR2(1) | Define se é órgão publico Sim (S) ou Não (N) | OPERACIONAL | — |
| BASE_CALCULO | VARCHAR2(200) | Define a base de cálculo que vem do cadastro de formula | OPERACIONAL | — |
| ALIQUOTA | VARCHAR2(200) | Define a alíquota do imposto que vem do cadastro de formula | OPERACIONAL | — |
| CST | VARCHAR2(3) | CST referente a nova tributação do CBS, IBS E IS | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Classificação Tributária do IBS e da CBS; os três primeiros dígitos são idênticos ao CST-IBS/CBS | OPERACIONAL | — |
| ORIGEM_MERCADORIA | VARCHAR2(30) | Origem da mercadoria disponível da 238 | OPERACIONAL | — |
| TIPO_MERC | VARCHAR2(100) | Tipo da mercadoria disponível na 238 | OPERACIONAL | — |
| VALOR_ALIQUOTA | NUMBER(10,4) | Valor da alíquota do imposto | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro na tabela. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro na tabela. | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de inativação do registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
