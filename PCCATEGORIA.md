# 📊 Tabela: PCCATEGORIA

### Estrutura de Colunas e Restrições

     Tabela              Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCATEGORIA              CODSEC   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCATEGORIA        CODCATEGORIA   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCATEGORIA           CATEGORIA  VARCHAR2(40)                                                Sem descrição            OPERACIONAL                        —
PCCATEGORIA IDINTEGRACAOCIASHOP VARCHAR2(250)      Referência da categoria no E-commerce CiaShop            OPERACIONAL                        —
PCCATEGORIA      ENVIAECOMMERCE   VARCHAR2(1) Identifica se o produto será enviado ao e-commerce            OPERACIONAL                        —
PCCATEGORIA          DTULTALTER          DATE                           Data da ultima alteração            OPERACIONAL                        —
PCCATEGORIA          DTCADASTRO          DATE                                   Data de cadastro            OPERACIONAL                        —
PCCATEGORIA          DTMXSALTER          DATE                                                Sem descrição            OPERACIONAL                        —
PCCATEGORIA              STATUS   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCCATEGORIA           DTALTERC5  TIMESTAMP(6)                                     Data alteracao            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*