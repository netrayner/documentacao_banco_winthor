# 📊 Tabela: PCRESTRICAOAVANCADA

### Estrutura de Colunas e Restrições

             Tabela                Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOAVANCADA                CODIGO  NUMBER(10,0)                 Código da Restrição Avançada    CHAVE PRIMÁRIA (PK)                        —
PCRESTRICAOAVANCADA             DESCRICAO  VARCHAR2(70)                           Descrição Resumida            OPERACIONAL                        —
PCRESTRICAOAVANCADA    DESCRICAODETALHADA VARCHAR2(300)                          Descrição Detalhada            OPERACIONAL                        —
PCRESTRICAOAVANCADA           DATAINICIAL          DATE                                 Data Inicial            OPERACIONAL                        —
PCRESTRICAOAVANCADA             DATAFINAL          DATE                                   Data Final            OPERACIONAL                        —
PCRESTRICAOAVANCADA         TIPORESTRICAO   VARCHAR2(1) Tipo de Restrição (Exclusividade, Proibição)            OPERACIONAL                        —
PCRESTRICAOAVANCADA       LIBERARCOMSENHA   VARCHAR2(1)                            Liberar com Senha            OPERACIONAL                        —
PCRESTRICAOAVANCADA         TIPOVALIDACAO   VARCHAR2(1)      Tipo de validação (Capa, Itens e Ambos)            OPERACIONAL                        —
PCRESTRICAOAVANCADA VIGENCIAINDETERMINADA   VARCHAR2(1)      Define se a vigência será indeterminada            OPERACIONAL                        —
PCRESTRICAOAVANCADA     CODFILTROAVANCADO  NUMBER(10,0)                    Código do filtro avançado CHAVE ESTRANGEIRA (FK)           PCFILTROAVANCADO

---
*Documentação gerada automaticamente.*