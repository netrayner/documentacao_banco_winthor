# 📊 Tabela: PCCOMODMAPASEP

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMODMAPASEP      NUMMAPASEP  NUMBER(8,0)               Número do mapa            OPERACIONAL                        —
PCCOMODMAPASEP   NUMTRANSVENDA NUMBER(10,0) Número de transação de saída            OPERACIONAL                        —
PCCOMODMAPASEP       DTEMISSAO         DATE      Data da emissão do mapa            OPERACIONAL                        —
PCCOMODMAPASEP      CODFUNCSEP  NUMBER(8,0)          Código do separador            OPERACIONAL                        —
PCCOMODMAPASEP CODFUNCEMITENTE  NUMBER(8,0)           Código do emitente            OPERACIONAL                        —
PCCOMODMAPASEP          QTVIAS  NUMBER(2,0)   Quantidade de vias do mapa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*