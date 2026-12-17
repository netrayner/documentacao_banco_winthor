# 📊 Tabela: PCPRODUTNUTRI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUXILIAR | NUMBER(16,0) | codauxiliar | CHAVE PRIMÁRIA (PK) | — |
| PORCAO | VARCHAR2(35) | porcao | OPERACIONAL | — |
| VALORCALORICO | NUMBER(8,3) | valorcalorico | OPERACIONAL | — |
| VDVALORCALORICO | NUMBER(8,3) | vdvalorcalorico | OPERACIONAL | — |
| CARBOIDRATOS | NUMBER(8,3) | carboidratos | OPERACIONAL | — |
| VDCARBOIDRATOS | NUMBER(8,3) | vdcarboidratos | OPERACIONAL | — |
| PROTEINAS | NUMBER(8,3) | proteinas | OPERACIONAL | — |
| VDPROTEINAS | NUMBER(8,3) | vdproteinas | OPERACIONAL | — |
| GORDURATOTAL | NUMBER(8,3) | gorduratotal | OPERACIONAL | — |
| VDGORDURATOTAL | NUMBER(8,3) | vdgorduratotal | OPERACIONAL | — |
| GORDURASATURADA | NUMBER(8,3) | gordurasaturada | OPERACIONAL | — |
| VDGORDURASATURADA | NUMBER(8,3) | vdgordurasaturada | OPERACIONAL | — |
| COLESTEROL | NUMBER(8,3) | colesterol | OPERACIONAL | — |
| VDCOLESTEROL | NUMBER(8,3) | vdcolesterol | OPERACIONAL | — |
| FIBRAALIMENTAR | NUMBER(8,3) | fibraalimentar | OPERACIONAL | — |
| VDFIBRAALIMENTAR | NUMBER(8,3) | vdfibraalimentar | OPERACIONAL | — |
| CALCIO | NUMBER(8,3) | calcio | OPERACIONAL | — |
| VDCALCIO | NUMBER(8,3) | vdcalcio | OPERACIONAL | — |
| FERRO | NUMBER(8,3) | ferro | OPERACIONAL | — |
| VDFERRO | NUMBER(8,3) | vdferro | OPERACIONAL | — |
| SODIO | NUMBER(8,3) | sodio | OPERACIONAL | — |
| VDSODIO | NUMBER(8,3) | vdsodio | OPERACIONAL | — |
| UNIDADEPORCAO | VARCHAR2(2) | unidadeporcao | OPERACIONAL | — |
| GORDURATRANS | NUMBER(8,3) | Indica o valor nutricional da gordura tans. | OPERACIONAL | — |
| VDGORDURATRANS | NUMBER(8,3) | Indica o valor para consumo diario de gordura trans | OPERACIONAL | — |
| CODIGO | VARCHAR2(6) | Código da informação nutricional | OPERACIONAL | — |
| VALORENERGETICO | NUMBER(8,3) | Valor energético (Kcal) | OPERACIONAL | — |
| ACUCARESTOT | NUMBER(8,3) | Açúcares totais (g) | OPERACIONAL | — |
| ACUCARESADIC | NUMBER(8,3) | Açúcares adicionados(g) | OPERACIONAL | — |
| MEDIDACASEIRA | NUMBER(8,3) | Medida caseira | OPERACIONAL | — |
| VDVALORENERGETICO | NUMBER(8,3) | Indica o valor para consumo diário Valor energético | OPERACIONAL | — |
| VDACUCARESTOT | NUMBER(8,3) | Indica o valor para consumo diario Açúcares totais | OPERACIONAL | — |
| VDACUCARESADIC | NUMBER(8,3) | Indica o valor para consumo diario Açúcares adicionados | OPERACIONAL | — |
| VDMEDIDACASEIRA | NUMBER(8,3) | Indica o valor para consumo diario Medida caseira | OPERACIONAL | — |
| PARTEDECIMALMEDIDACASEIRA | NUMBER(2,0) | \tReferente a Parte Decimal da Medida Caseira do MGV7 | OPERACIONAL | — |
| MEDIDACASEIRAUTILIZADA | NUMBER(3,0) | Referente a Medida Caseira Utilizada MGV7\t | OPERACIONAL | — |
| VALORENERGETICO100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| CARBOIDRATOS100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| ACUCARESTOT100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| ACUCARESADIC100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| PROTEINAS100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| GORDURATOTAL100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| GORDURASATURADA100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| GORDURATRANS100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| FIBRAALIMENTAR100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| SODIO100G | NUMBER(11,3) | Quantidade referente a uma embalagem de 100g | OPERACIONAL | — |
| PORCAOEMB | NUMBER(8,3) | Referente a porção por embalagem na integração com MGV7 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
