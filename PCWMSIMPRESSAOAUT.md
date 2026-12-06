# 📊 Tabela: PCWMSIMPRESSAOAUT

### Estrutura de Colunas e Restrições

           Tabela          Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSIMPRESSAOAUT       CODFILIAL  VARCHAR2(2) Filial da configuração            OPERACIONAL                        —
PCWMSIMPRESSAOAUT         CODCONF  NUMBER(8,0) Código da configuração    CHAVE PRIMÁRIA (PK)                        —
PCWMSIMPRESSAOAUT          TIPOOS  NUMBER(4,0)            Tipo da O.S            OPERACIONAL                        —
PCWMSIMPRESSAOAUT         TIPODOC      CHAR(1)      Tipo do Documento            OPERACIONAL                        —
PCWMSIMPRESSAOAUT NOME_IMPRESSORA VARCHAR2(60)     Nome da Impressora            OPERACIONAL                        —
PCWMSIMPRESSAOAUT      DTCADASTRO         DATE       Data de cadastro            OPERACIONAL                        —
PCWMSIMPRESSAOAUT       CODROTINA  NUMBER(6,0)       Código da rotina            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*