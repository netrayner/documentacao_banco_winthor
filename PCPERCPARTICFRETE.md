# 📊 Tabela: PCPERCPARTICFRETE

### Estrutura de Colunas e Restrições

           Tabela       Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERCPARTICFRETE       CODIGO  NUMBER(6,0)                             Código do Registro    CHAVE PRIMÁRIA (PK)                        —
PCPERCPARTICFRETE    CODFILIAL  VARCHAR2(2)                               Código da Filial            OPERACIONAL                        —
PCPERCPARTICFRETE     VLINICIO NUMBER(18,6)                         Faixa de Valor inicial            OPERACIONAL                        —
PCPERCPARTICFRETE      VLFINAL NUMBER(18,6)                           Faixa de Valor Final            OPERACIONAL                        —
PCPERCPARTICFRETE PERCPARTICIP NUMBER(18,6) Percentual de participação da empresa no frete            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*