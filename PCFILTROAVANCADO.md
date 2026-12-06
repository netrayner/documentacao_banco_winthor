# 📊 Tabela: PCFILTROAVANCADO

### Estrutura de Colunas e Restrições

          Tabela        Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILTROAVANCADO        CODIGO NUMBER(10,0)                            Código do filtro avançado    CHAVE PRIMÁRIA (PK)                        —
PCFILTROAVANCADO     DESCRICAO VARCHAR2(70)                         Descrição do filtro avançado            OPERACIONAL                        —
PCFILTROAVANCADO     CODLAYOUT  NUMBER(4,0)                                     Código do layout            OPERACIONAL                        —
PCFILTROAVANCADO TIPOVALIDACAO  VARCHAR2(1) Tipo de validação (Individual, Consolidado ou Ambos)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*