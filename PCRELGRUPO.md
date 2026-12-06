# 📊 Tabela: PCRELGRUPO

### Estrutura de Colunas e Restrições

    Tabela           Coluna Tipo/Tamanho  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRELGRUPO         CODGRUPO  NUMBER(8,0)     Código do Grupo.    CHAVE PRIMÁRIA (PK)                        —
PCRELGRUPO     CODRELATORIO  NUMBER(4,0) Código do Relatório.            OPERACIONAL                        —
PCRELGRUPO            ORDEM  NUMBER(3,0)      Ordem do Grupo.            OPERACIONAL                        —
PCRELGRUPO        DESCRICAO VARCHAR2(80)           Descrição.            OPERACIONAL                        —
PCRELGRUPO EXIBE_VLCONTABIL  VARCHAR2(1)  Exibir Vl.Contábil.            OPERACIONAL                        —
PCRELGRUPO     EXIBE_VLBASE  VARCHAR2(1)      Exibir Vl.Base.            OPERACIONAL                        —
PCRELGRUPO     EXIBE_VLICMS  VARCHAR2(1)      Exibir Vl.ICMS.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*