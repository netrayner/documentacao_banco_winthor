# 📊 Tabela: PCSERVICOEDI

### Estrutura de Colunas e Restrições

      Tabela           Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOEDI    CODSERVICOEDI  NUMBER(6,0)    Código do Serviço de EDI    CHAVE PRIMÁRIA (PK)                        —
PCSERVICOEDI   NOMESERVICOEDI VARCHAR2(20)             Nome do Serviço            OPERACIONAL                        —
PCSERVICOEDI      TIPOSERVICO  NUMBER(3,0)             Tipo de Serviço            OPERACIONAL                        —
PCSERVICOEDI            GRUPO  VARCHAR2(1)                       Grupo            OPERACIONAL                        —
PCSERVICOEDI        ULTSEQARQ  NUMBER(6,0) Última Sequência do Arquivo            OPERACIONAL                        —
PCSERVICOEDI     AGRUPAFILIAL  VARCHAR2(1)       Agrupar Filial (S/N).            OPERACIONAL                        —
PCSERVICOEDI CODFILIALPRINCIP  VARCHAR2(2) Código da Filial Principal.            OPERACIONAL                        —
PCSERVICOEDI      INTEGRADORA  NUMBER(6,0)       Código da Integradora            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*