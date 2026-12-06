# 📊 Tabela: PCSECAO

### Estrutura de Colunas e Restrições

 Tabela              Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSECAO              CODSEC   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSECAO           DESCRICAO  VARCHAR2(40)                                                Sem descrição            OPERACIONAL                        —
PCSECAO             CODEPTO   NUMBER(6,0)                                                Sem descrição            OPERACIONAL                        —
PCSECAO               QTMAX  NUMBER(10,3)                                                Sem descrição            OPERACIONAL                        —
PCSECAO                TIPO   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCSECAO        CODSECNESTLE   NUMBER(6,0)                                                Sem descrição            OPERACIONAL                        —
PCSECAO               LINHA  VARCHAR2(20)                                   Linha do produto            OPERACIONAL                        —
PCSECAO          DTEXCLUSAO          DATE                              Data exclusão produto            OPERACIONAL                        —
PCSECAO IDINTEGRACAOCIASHOP VARCHAR2(250)          Referência da seção no E-commerce CiaShop            OPERACIONAL                        —
PCSECAO      ENVIAECOMMERCE   VARCHAR2(1) Identifica se o produto será enviado ao e-commerce            OPERACIONAL                        —
PCSECAO          DTULTALTER          DATE                           Data da ultima alteração            OPERACIONAL                        —
PCSECAO          DTCADASTRO          DATE                                   Data de cadastro            OPERACIONAL                        —
PCSECAO          DTMXSALTER          DATE                                                Sem descrição            OPERACIONAL                        —
PCSECAO              STATUS   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCSECAO           DTALTERC5  TIMESTAMP(6)                                     Data alteracao            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*