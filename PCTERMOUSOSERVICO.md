# 📊 Tabela: PCTERMOUSOSERVICO

### Estrutura de Colunas e Restrições

           Tabela        Coluna  Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTERMOUSOSERVICO   CODTERMOUSO  NUMBER(10,0)                 Código de identificação do termo de uso    CHAVE PRIMÁRIA (PK)                        —
PCTERMOUSOSERVICO          CNPJ  VARCHAR2(50)                                                    CNPJ            OPERACIONAL                        —
PCTERMOUSOSERVICO USUARIOLOGADO  VARCHAR2(50)                Email do usuário que executou a operação            OPERACIONAL                        —
PCTERMOUSOSERVICO          DATA          DATE                            Data da execução da operação            OPERACIONAL                        —
PCTERMOUSOSERVICO   TIPOSERVICO VARCHAR2(255) Para qual tipo de serviço o termo de uso foi respondido            OPERACIONAL                        —
PCTERMOUSOSERVICO       DESTINO VARCHAR2(255)                              Quem vai usar este serviço            OPERACIONAL                        —
PCTERMOUSOSERVICO        ACEITO       CHAR(1)                     Se o termo de uso foi aceito ou não            OPERACIONAL                        —
PCTERMOUSOSERVICO       ARQUIVO          CLOB                                 Arquivo do termo de uso            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*