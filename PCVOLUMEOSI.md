# 📊 Tabela: PCVOLUMEOSI

### Estrutura de Colunas e Restrições

     Tabela      Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVOLUMEOSI       NUMOS NUMBER(16,0)                                    Número da ordem de serviço            OPERACIONAL                        —
PCVOLUMEOSI      NUMVOL  NUMBER(6,0)                    Número do volume de localização do produto            OPERACIONAL                        —
PCVOLUMEOSI     CODFUNC  NUMBER(8,0) Matricula do funcionário que realizou a separaração do volume            OPERACIONAL                        —
PCVOLUMEOSI     CODPROD NUMBER(16,0)                            Código de identificação do produto            OPERACIONAL                        —
PCVOLUMEOSI  QTSEPARADA NUMBER(16,0)                   Quantidade do produto separada para produto            OPERACIONAL                        —
PCVOLUMEOSI     NUMLOTE NUMBER(20,0)                         Número do lote informado pelo produto            OPERACIONAL                        —
PCVOLUMEOSI CODAUXILIAR VARCHAR2(20)                                    Código de barra do produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*