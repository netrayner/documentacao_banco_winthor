# 📊 Tabela: PCFAIXASATRASO

### Estrutura de Colunas e Restrições

        Tabela           Coluna  Tipo/Tamanho                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFAIXASATRASO           CODIGO   NUMBER(8,0)                                                        Código da faixa de atraso    CHAVE PRIMÁRIA (PK)                        —
PCFAIXASATRASO    QTDMINIMADIAS   NUMBER(3,0)                                                                Quantidade mínima            OPERACIONAL                        —
PCFAIXASATRASO    QTDMAXIMADIAS   NUMBER(3,0)                                                                Quantidade máxima            OPERACIONAL                        —
PCFAIXASATRASO CAMINHORELATORIO VARCHAR2(100)                                                  Caminho do arquivo de relatório            OPERACIONAL                        —
PCFAIXASATRASO      TIPOGERACAO   VARCHAR2(2)                                                       Tipo de geração do arquivo            OPERACIONAL                        —
PCFAIXASATRASO  MODELORELATORIO   NUMBER(3,0)                                                    Modelo do relatório utilizado            OPERACIONAL                        —
PCFAIXASATRASO     ENVIARBOLETO   VARCHAR2(1)                                                 Envia boleto bancário via e-mail            OPERACIONAL                        —
PCFAIXASATRASO     TIPOOPERACAO   VARCHAR2(1) Tipo de operação: Por faixa de atraso ou Por faixa de atraso/aviso de vencimento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*