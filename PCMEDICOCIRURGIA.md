# 📊 Tabela: PCMEDICOCIRURGIA

### Estrutura de Colunas e Restrições

          Tabela            Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMEDICOCIRURGIA CODMEDICOCIRURGIA   NUMBER(6,0)         Cód. Médico    CHAVE PRIMÁRIA (PK)                        —
PCMEDICOCIRURGIA              NOME  VARCHAR2(40)      Nome do Médico            OPERACIONAL                        —
PCMEDICOCIRURGIA            NUMCRM  VARCHAR2(14)          Número CRM            OPERACIONAL                        —
PCMEDICOCIRURGIA          ENDERECO  VARCHAR2(70)            Endereço            OPERACIONAL                        —
PCMEDICOCIRURGIA       COMPLEMENTO  VARCHAR2(20)         Complemento            OPERACIONAL                        —
PCMEDICOCIRURGIA               CEP   VARCHAR2(9)                 CEP            OPERACIONAL                        —
PCMEDICOCIRURGIA            CIDADE  VARCHAR2(30)              Cidade            OPERACIONAL                        —
PCMEDICOCIRURGIA                UF   VARCHAR2(2)                  UF            OPERACIONAL                        —
PCMEDICOCIRURGIA          TELEFONE  VARCHAR2(20)            Telefone            OPERACIONAL                        —
PCMEDICOCIRURGIA               FAX  VARCHAR2(20)                 Fax            OPERACIONAL                        —
PCMEDICOCIRURGIA           DATACAD          DATE       Data Cadastro            OPERACIONAL                        —
PCMEDICOCIRURGIA             EMAIL VARCHAR2(100)               Email            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*