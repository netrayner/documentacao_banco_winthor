# 📊 Tabela: PCSITTRIBUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CST_IBS_CBS | VARCHAR2(3) | Código de Situação Tributária do IBS e da CBS. Este código de três dígitos define a tributação de uma operação, como "Tributação Integral", "Alíquota Zero", "Isenção", entre outros | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO_CST_IBS_CBS | VARCHAR2(4000) | Descrição do Código de Situação Tributária. É o nome completo e detalhado do CST_IBS_CBS | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Código de Classificação Tributária. Um código mais granular que especifica a situação tributária de forma mais detalhada dentro de um CST_IBS_CBS | CHAVE PRIMÁRIA (PK) | — |
| NOME_CCLASSTRIB | VARCHAR2(4000) | Nome do Código de Classificação Tributária. O nome completo e legível do CCLASSTRIB | OPERACIONAL | — |
| DESCRICAO_CCLASSTRIB | VARCHAR2(4000) | Descrição detalhada do Código de Classificação Tributária. Fornece uma explicação completa da situação tributária. | OPERACIONAL | — |
| LC_REDACAO | VARCHAR2(4000) | Referência à redação da Lei Complementar que define a regra tributária em questão. | OPERACIONAL | — |
| LC_214_25 | VARCHAR2(4000) | Referência à Lei Complementar nº 214/25, legislação específica usada como base para a reforma | OPERACIONAL | — |
| TIPO_DE_ALIQUOTA | VARCHAR2(4000) | Define o tipo de alíquota aplicada, como "Tipo de Alíquota", "Padrão", etc | OPERACIONAL | — |
| PREDIBS | NUMBER(12,4) | Percentual de redução da alíquota do Imposto sobre Bens e Serviços (IBS) | OPERACIONAL | — |
| PREDCBS | NUMBER(12,4) | Percentual de redução da alíquota da Contribuição Social sobre Bens e Serviços (CBS) | OPERACIONAL | — |
| IND_REDUTORBC | NUMBER(6,0) | Indicador de Redutor de Base de Cálculo. Sinaliza se há um redutor de base de cálculo aplicável à operação | OPERACIONAL | — |
| IND_GTRIBREGULAR | NUMBER(6,0) | Indicador de Grupo de Tributação Regular. Sinaliza se a situação tributária pertence ao regime regular | OPERACIONAL | — |
| IND_CREDPRES | NUMBER(6,0) | Indicador de Crédito Presumido. Sinaliza se há crédito presumido na operação | OPERACIONAL | — |
| INDMONO | NUMBER(6,0) | Indicador de Tributação Monofásica. Indica se a operação está sujeita a um regime de tributação monofásica | OPERACIONAL | — |
| INDMONORETEN | NUMBER(6,0) | Indicador de Tributação Monofásica com Retenção. Indica se a tributação monofásica envolve retenção | OPERACIONAL | — |
| INDMONORET | NUMBER(6,0) | Indicador de Tributação Monofásica Retida. Indica se o imposto já foi retido na fonte | OPERACIONAL | — |
| INDMONODIF | NUMBER(6,0) | Indicador de Tributação Monofásica Diferida. Indica se a tributação monofásica é diferida | OPERACIONAL | — |
| DINIVIG | DATE | Data de Início da Vigência. A data a partir da qual este código de classificação é válido | OPERACIONAL | — |
| DFIMVIG | DATE | Data de Fim da Vigência. A data em que a validade deste código se encerra | OPERACIONAL | — |
| DATAATUALIZACAO | DATE | Data da última atualização do registro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro do registro no sistema. O valor padrão é a data atual | OPERACIONAL | — |
| IND_REDUTOR_BC | VARCHAR2(1) | Indicador de Redutor de Base de Cálculo. Sinaliza se há um redutor de base de cálculo aplicável à operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
