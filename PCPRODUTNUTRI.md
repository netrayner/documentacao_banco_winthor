# 📊 Tabela: PCPRODUTNUTRI

### Estrutura de Colunas e Restrições

       Tabela                    Coluna Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTNUTRI               CODAUXILIAR NUMBER(16,0)                                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTNUTRI                    PORCAO VARCHAR2(35)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI             VALORCALORICO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI           VDVALORCALORICO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI              CARBOIDRATOS  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI            VDCARBOIDRATOS  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                 PROTEINAS  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI               VDPROTEINAS  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI              GORDURATOTAL  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI            VDGORDURATOTAL  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI           GORDURASATURADA  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI         VDGORDURASATURADA  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                COLESTEROL  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI              VDCOLESTEROL  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI            FIBRAALIMENTAR  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI          VDFIBRAALIMENTAR  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                    CALCIO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                  VDCALCIO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                     FERRO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                   VDFERRO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                     SODIO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI                   VDSODIO  NUMBER(8,3)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI             UNIDADEPORCAO  VARCHAR2(2)                                                     Sem descrição            OPERACIONAL                        —
PCPRODUTNUTRI              GORDURATRANS  NUMBER(8,3)             Indica o valor nutricional da gordura tans.            OPERACIONAL                        —
PCPRODUTNUTRI            VDGORDURATRANS  NUMBER(8,3)     Indica o valor para consumo diario de gordura trans            OPERACIONAL                        —
PCPRODUTNUTRI                    CODIGO  VARCHAR2(6)                        Código da informação nutricional            OPERACIONAL                        —
PCPRODUTNUTRI           VALORENERGETICO  NUMBER(8,3)                                 Valor energético (Kcal)            OPERACIONAL                        —
PCPRODUTNUTRI               ACUCARESTOT  NUMBER(8,3)                                     Açúcares totais (g)            OPERACIONAL                        —
PCPRODUTNUTRI              ACUCARESADIC  NUMBER(8,3)                                 Açúcares adicionados(g)            OPERACIONAL                        —
PCPRODUTNUTRI             MEDIDACASEIRA  NUMBER(8,3)                                          Medida caseira            OPERACIONAL                        —
PCPRODUTNUTRI         VDVALORENERGETICO  NUMBER(8,3)     Indica o valor para consumo diário Valor energético            OPERACIONAL                        —
PCPRODUTNUTRI             VDACUCARESTOT  NUMBER(8,3)      Indica o valor para consumo diario Açúcares totais            OPERACIONAL                        —
PCPRODUTNUTRI            VDACUCARESADIC  NUMBER(8,3) Indica o valor para consumo diario Açúcares adicionados            OPERACIONAL                        —
PCPRODUTNUTRI           VDMEDIDACASEIRA  NUMBER(8,3)       Indica o valor para consumo diario Medida caseira            OPERACIONAL                        —
PCPRODUTNUTRI PARTEDECIMALMEDIDACASEIRA  NUMBER(2,0)   \tReferente a Parte Decimal da Medida Caseira do MGV7            OPERACIONAL                        —
PCPRODUTNUTRI    MEDIDACASEIRAUTILIZADA  NUMBER(3,0)             Referente a Medida Caseira Utilizada MGV7\t            OPERACIONAL                        —
PCPRODUTNUTRI       VALORENERGETICO100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI          CARBOIDRATOS100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI           ACUCARESTOT100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI          ACUCARESADIC100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI             PROTEINAS100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI          GORDURATOTAL100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI       GORDURASATURADA100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI          GORDURATRANS100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI        FIBRAALIMENTAR100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI                 SODIO100G NUMBER(11,3)            Quantidade referente a uma embalagem de 100g            OPERACIONAL                        —
PCPRODUTNUTRI                 PORCAOEMB  NUMBER(8,3) Referente a porção por embalagem na integração com MGV7            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*