# 📊 Tabela: PCONBOARDPAGE

### Estrutura de Colunas e Restrições

       Tabela       Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCONBOARDPAGE       IDPAGE   NUMBER(6,0)                    Código da Página    CHAVE PRIMÁRIA (PK)                        —
PCONBOARDPAGE    IDONBOARD   NUMBER(6,0)                Código do Onboard FK            OPERACIONAL                        —
PCONBOARDPAGE    SEQUENCIA   NUMBER(3,0)     Sequencia de Exibição da Página            OPERACIONAL                        —
PCONBOARDPAGE TIPOCONTEUDO  VARCHAR2(10)          Tipo de Conteúdo da Página            OPERACIONAL                        —
PCONBOARDPAGE       TITULO  VARCHAR2(50)                    Título da Página            OPERACIONAL                        —
PCONBOARDPAGE   EXPLICACAO VARCHAR2(200)                Explicação da Página            OPERACIONAL                        —
PCONBOARDPAGE    ICOBASE64          CLOB                     Ícone da Página            OPERACIONAL                        —
PCONBOARDPAGE SOMENTEADMIN   VARCHAR2(1) Permissão de Visualização da Página            OPERACIONAL                        —
PCONBOARDPAGE      BINARIO          BLOB          Arquivo de Mídia da Página            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*