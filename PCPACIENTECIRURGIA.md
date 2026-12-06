# 📊 Tabela: PCPACIENTECIRURGIA

### Estrutura de Colunas e Restrições

            Tabela              Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPACIENTECIRURGIA CODPACIENTECIRURGIA   NUMBER(9,0)       Cód. Paciente    CHAVE PRIMÁRIA (PK)                        —
PCPACIENTECIRURGIA                NOME  VARCHAR2(40)    Nome do Paciente            OPERACIONAL                        —
PCPACIENTECIRURGIA        NUMDOCUMENTO  VARCHAR2(14)    Número Documento            OPERACIONAL                        —
PCPACIENTECIRURGIA            ENDERECO  VARCHAR2(70)            Endereço            OPERACIONAL                        —
PCPACIENTECIRURGIA         COMPLEMENTO  VARCHAR2(20)         Complemento            OPERACIONAL                        —
PCPACIENTECIRURGIA                 CEP   VARCHAR2(9)                 CEP            OPERACIONAL                        —
PCPACIENTECIRURGIA              CIDADE  VARCHAR2(30)              Cidade            OPERACIONAL                        —
PCPACIENTECIRURGIA                  UF   VARCHAR2(2)                  UF            OPERACIONAL                        —
PCPACIENTECIRURGIA            TELEFONE  VARCHAR2(20)            Telefone            OPERACIONAL                        —
PCPACIENTECIRURGIA                 FAX  VARCHAR2(20)                 Fax            OPERACIONAL                        —
PCPACIENTECIRURGIA             DATACAD          DATE       Data Cadastro            OPERACIONAL                        —
PCPACIENTECIRURGIA               EMAIL VARCHAR2(100)               Email            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*