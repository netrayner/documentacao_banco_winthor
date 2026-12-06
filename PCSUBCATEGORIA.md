# 📊 Tabela: PCSUBCATEGORIA

### Estrutura de Colunas e Restrições

        Tabela              Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUBCATEGORIA              CODSEC   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIA        CODCATEGORIA   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIA     CODSUBCATEGORIA   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIA        SUBCATEGORIA  VARCHAR2(40)                                                Sem descrição            OPERACIONAL                        —
PCSUBCATEGORIA IDINTEGRACAOCIASHOP VARCHAR2(250)  Referência da sub-categoria no E-commerce CiaShop            OPERACIONAL                        —
PCSUBCATEGORIA      ENVIAECOMMERCE   VARCHAR2(1) Identifica se o produto será enviado ao e-commerce            OPERACIONAL                        —
PCSUBCATEGORIA          DTMXSALTER          DATE                                                Sem descrição            OPERACIONAL                        —
PCSUBCATEGORIA              STATUS   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCSUBCATEGORIA          DTULTALTER          DATE    Data da última alteração feita na subcategoria.            OPERACIONAL                        —
PCSUBCATEGORIA          DTCADASTRO          DATE                   Data do cadastro da subcategoria            OPERACIONAL                        —
PCSUBCATEGORIA           DTALTERC5  TIMESTAMP(6)                                     DATA ALTERACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*