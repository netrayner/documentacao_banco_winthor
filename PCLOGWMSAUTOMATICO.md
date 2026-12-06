# 📊 Tabela: PCLOGWMSAUTOMATICO

### Estrutura de Colunas e Restrições

            Tabela               Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGWMSAUTOMATICO            CODFILIAL   VARCHAR2(2)           Filial do processamento            OPERACIONAL                        —
PCLOGWMSAUTOMATICO        IDENTIFICADOR  VARCHAR2(15) Identificador do campo relacional            OPERACIONAL                        —
PCLOGWMSAUTOMATICO               CODIGO  NUMBER(10,0)           Código do Identificador            OPERACIONAL                        —
PCLOGWMSAUTOMATICO DTPROCESSOAUTOMATICO          DATE  Data do processamento automatico            OPERACIONAL                        —
PCLOGWMSAUTOMATICO                  OBS VARCHAR2(300) Observações sobre o processamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*