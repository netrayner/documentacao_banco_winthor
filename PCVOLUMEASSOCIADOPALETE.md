# 📊 Tabela: PCVOLUMEASSOCIADOPALETE

### Estrutura de Colunas e Restrições

                 Tabela          Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVOLUMEASSOCIADOPALETE          NUMVOL VARCHAR2(40)                           Número do volume    CHAVE PRIMÁRIA (PK)                        —
PCVOLUMEASSOCIADOPALETE       CODPALETE VARCHAR2(80)                           Código do palete    CHAVE PRIMÁRIA (PK)                        —
PCVOLUMEASSOCIADOPALETE          NUMSEQ NUMBER(10,0)                        Número da sequência            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE            DATA         DATE                           Data da inclusão            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE         CODFUNC  NUMBER(6,0)          Código do funcionário que incluiu            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE          CODBOX  NUMBER(6,0)                              Código do Box            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE         CODROTA  NUMBER(6,0)                             Código da Rota            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE DTASSOCIACAOBOX         DATE                  Data de associação do box            OPERACIONAL                        —
PCVOLUMEASSOCIADOPALETE  CODFUNCASSCBOX  NUMBER(6,0) Código do funcionário que associou ao box.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*