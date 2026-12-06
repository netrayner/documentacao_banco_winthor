# 📊 Tabela: PCWMSBLOQEST

### Estrutura de Colunas e Restrições

      Tabela      Coluna Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSBLOQEST CODENDERECO NUMBER(10,0)                                          Código do endereço bloqueado            OPERACIONAL                        —
PCWMSBLOQEST     CODPROD NUMBER(10,0)                                         código do produto no endereço            OPERACIONAL                        —
PCWMSBLOQEST        TIPO  VARCHAR2(2) Tipo do bloqueio, 'BC' , bloqueio comercial e BL , bloqueio logistico            OPERACIONAL                        —
PCWMSBLOQEST          QT NUMBER(20,6)                                                  Quantidade bloqueada            OPERACIONAL                        —
PCWMSBLOQEST       DTVAL         DATE                     Data de validade do produto bloqueado no endereço            OPERACIONAL                        —
PCWMSBLOQEST    NUMBONUS  NUMBER(6,0)                                                      Numero do bônus.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*