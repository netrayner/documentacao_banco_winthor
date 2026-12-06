# 📊 Tabela: PCESTENDLOJA

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTENDLOJA        CODPROD  NUMBER(6,0)            Código do produto            OPERACIONAL                        —
PCESTENDLOJA    CODENDERECO NUMBER(10,0)           Código do endereço            OPERACIONAL                        —
PCESTENDLOJA PONTOREPOSICAO  NUMBER(8,2)           Ponto de reposição            OPERACIONAL                        —
PCESTENDLOJA     CAPACIDADE  NUMBER(8,2)                   Capacidade            OPERACIONAL                        —
PCESTENDLOJA      CODFILIAL  VARCHAR2(2) Codigo da filial do endereco            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*