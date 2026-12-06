# 📊 Tabela: PCVERSAOBD

### Estrutura de Colunas e Restrições

    Tabela          Coluna  Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVERSAOBD          ROTINA  VARCHAR2(50)                     Rotina que altera o BD    CHAVE PRIMÁRIA (PK)                        —
PCVERSAOBD           OPCAO   NUMBER(6,0)                            Opção da rotina    CHAVE PRIMÁRIA (PK)                        —
PCVERSAOBD          VERSAO  VARCHAR2(15)                     Versão atual da rotina            OPERACIONAL                        —
PCVERSAOBD       DESCRICAO VARCHAR2(255)     Descrição que será mostrada ao usuário            OPERACIONAL                        —
PCVERSAOBD   DTATUALIZACAO          DATE                                        Sem descrição            OPERACIONAL                        —
PCVERSAOBD DTSINCRONIZACAO          DATE Data da ultima sincronização do CCW Agente            OPERACIONAL                        —
PCVERSAOBD   DTBUILDROTINA          DATE                                        Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*