# 📊 Tabela: PCGRFISCALESP

### Estrutura de Colunas e Restrições

       Tabela       Coluna   Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRFISCALESP CODRELATORIO    NUMBER(4,0)                              CÓDIGO DO RELATORIO    CHAVE PRIMÁRIA (PK)                        —
PCGRFISCALESP       TITULO  VARCHAR2(200)                              TITULO DO RELATORIO            OPERACIONAL                        —
PCGRFISCALESP      TIPOMOV    VARCHAR2(1)         TIPO DE MOVIMENTAÇÃO(E-ENTRADA, S-SAÍDA)            OPERACIONAL                        —
PCGRFISCALESP        ORDEM VARCHAR2(1000)                   ORDENAÇÃO DOS CAMPOS(ORDER BY)            OPERACIONAL                        —
PCGRFISCALESP      VINCULO    VARCHAR2(1) Vincular entrada a ultima entrada ou metodo PEPS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*