# 📊 Tabela: PCINTEGRAFRETE

### Estrutura de Colunas e Restrições

        Tabela         Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRAFRETE      CODFILIAL  VARCHAR2(2)                      CÓDIGO FILIAL.    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRAFRETE  SEQCONHECNOTA NUMBER(10,0) SEQÜÊNCIA DO CONHECIMENTO DE NOTA .            OPERACIONAL                        —
PCINTEGRAFRETE      MANIFESTO NUMBER(15,0)                CÓDIGO DO MANIFESTO.    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRAFRETE        NUMNOTA  NUMBER(8,0)              NUMERO DE NOTA FISCAL.    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRAFRETE      CODTRANSP NUMBER(10,0)              CÓDIGO TRANSPORTADORA.            OPERACIONAL                        —
PCINTEGRAFRETE     NOMETRANSP VARCHAR2(25)                NOME TRANSPORTADORA.            OPERACIONAL                        —
PCINTEGRAFRETE         CODCLI NUMBER(10,0)                     CÓDIGO CLIENTE.            OPERACIONAL                        —
PCINTEGRAFRETE      PESOTOTAL NUMBER(18,6)                         PESO TOTAL.            OPERACIONAL                        —
PCINTEGRAFRETE    VOLUMETOTAL NUMBER(18,6)                       VOLUME TOTAL.            OPERACIONAL                        —
PCINTEGRAFRETE        VLRNOTA NUMBER(18,6)                      VALOR DA NOTA.            OPERACIONAL                        —
PCINTEGRAFRETE        VLFRETE NUMBER(18,6)                     VALOR DO FRETE.            OPERACIONAL                        —
PCINTEGRAFRETE     VLIMPOSTOS NUMBER(18,6)                 VALOR DOS IMPOSTOS.            OPERACIONAL                        —
PCINTEGRAFRETE        AD_VLEM NUMBER(18,6)                    VALOR ADICIONAL.            OPERACIONAL                        —
PCINTEGRAFRETE      QT_VOLUME  NUMBER(4,0)               QUANTIDADE DE VOLUME.            OPERACIONAL                        —
PCINTEGRAFRETE       DTEMISAO         DATE                    DATA DE EMISSÃO.            OPERACIONAL                        —
PCINTEGRAFRETE    DTEMISAOMAN         DATE       DATA DE EMISSÃO DO MANIFESTO.            OPERACIONAL                        —
PCINTEGRAFRETE        PERCICM NUMBER(10,2)                    PERCENTUAL ICMS.            OPERACIONAL                        —
PCINTEGRAFRETE      VLPEDAGIO NUMBER(18,6)                   VALOR DO PEDAGIO.            OPERACIONAL                        —
PCINTEGRAFRETE     VLDESCARGA NUMBER(18,6)                  VALOR DA DESCARGA.            OPERACIONAL                        —
PCINTEGRAFRETE REM_NOMEFILIAL VARCHAR2(40)                  NOME DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE   REM_ENDERECO VARCHAR2(40)              ENDEREÇO DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE     REM_BAIRRO VARCHAR2(20)                BAIRRO DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE     REM_CIDADE VARCHAR2(30)                CIDADE DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE         REM_UF  VARCHAR2(2)                    UF DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE        REM_CEP VARCHAR2(11)                   CEP DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE         REM_IE VARCHAR2(15)    INSCRIÇÃO ESTADUAL DO REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE        REM_CGC VARCHAR2(14)                   CGC DA REMETENTE.            OPERACIONAL                        —
PCINTEGRAFRETE EMI_NOMEFILIAL VARCHAR2(40)                    NOME DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE   EMI_ENDERECO VARCHAR2(40)                ENDEREÇO DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE     EMI_BAIRRO VARCHAR2(20)                  BAIRRO DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE     EMI_CIDADE VARCHAR2(30)                  CIDADE DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE         EMI_UF  VARCHAR2(2)                      UF DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE        EMI_CEP VARCHAR2(11)                     CEP DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE         EMI_IE VARCHAR2(15)      INSCRIÇÃO ESTADUAL DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE        EMI_CGC VARCHAR2(14)                     CGC DO EMISSOR.            OPERACIONAL                        —
PCINTEGRAFRETE ENT_NOMEFILIAL VARCHAR2(40)                    NOME DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE   ENT_ENDERECO VARCHAR2(40)                ENDEREÇO DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE     ENT_BAIRRO VARCHAR2(20)                  BAIRRO DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE     ENT_CIDADE VARCHAR2(30)                  CIDADE DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE         ENT_UF  VARCHAR2(2)                      UF DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE        ENT_CEP VARCHAR2(11)                     CEP DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE         ENT_IE VARCHAR2(15)      INSCRIÇÃO ESTADUAL DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE        ENT_CGC VARCHAR2(14)                     CGC DA ENTREGA.            OPERACIONAL                        —
PCINTEGRAFRETE         GERADO  VARCHAR2(1)                CONHECIMENTO GERADO.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*