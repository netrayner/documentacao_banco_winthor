# 📊 Tabela: PCATUALIZACAOBD

### Estrutura de Colunas e Restrições

         Tabela    Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCATUALIZACAOBD    ROTINA  VARCHAR2(40)                 Rotina que altera o BD    CHAVE PRIMÁRIA (PK)                        —
PCATUALIZACAOBD     OPCAO   NUMBER(6,0)                        Opção da rotina    CHAVE PRIMÁRIA (PK)                        —
PCATUALIZACAOBD    VERSAO  VARCHAR2(15)                 Versão atual da rotina            OPERACIONAL                        —
PCATUALIZACAOBD DESCRICAO VARCHAR2(150) Descrição que será mostrada ao usuário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*