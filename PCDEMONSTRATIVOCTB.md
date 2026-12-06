# 📊 Tabela: PCDEMONSTRATIVOCTB

### Estrutura de Colunas e Restrições

            Tabela              Coluna Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEMONSTRATIVOCTB          CODDEMONST  NUMBER(6,0)                                                  Campo chave que identifica o demonstrativo.     CHAVE PRIMÁRIA (PK)                        —
PCDEMONSTRATIVOCTB           DESCRICAO VARCHAR2(50)                                                          Campo que descreve o demonstrativo.             OPERACIONAL                        —
PCDEMONSTRATIVOCTB VALORNEGATIVOEXIBIR  VARCHAR2(1) Campo que identifica se valores negativos deverão exibir sinal negativo ou entre parênteses.             OPERACIONAL                        —
PCDEMONSTRATIVOCTB                 DFC  VARCHAR2(1)                                                                                   Compor DFC.            OPERACIONAL                        —
PCDEMONSTRATIVOCTB     NOTAEXPLICATIVA         CLOB                                              Informações da nota explicativa do demonstrativo            OPERACIONAL                        —
PCDEMONSTRATIVOCTB  DESCRICAOIMPRESSAO VARCHAR2(60)                                                                        Descrição da impressão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*