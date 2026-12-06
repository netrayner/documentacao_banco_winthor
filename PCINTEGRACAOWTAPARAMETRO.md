# 📊 Tabela: PCINTEGRACAOWTAPARAMETRO

### Estrutura de Colunas e Restrições

                  Tabela       Coluna   Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWTAPARAMETRO           ID         NUMBER             Identificador do parâmetro    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOWTAPARAMETRO      SERVICO   VARCHAR2(80) Identificador do serviço da integração            OPERACIONAL                        —
PCINTEGRACAOWTAPARAMETRO VERSAOORIGEM   VARCHAR2(20)        Versão que originou o parâmetro            OPERACIONAL                        —
PCINTEGRACAOWTAPARAMETRO    PARAMETRO  VARCHAR2(255)                     Chave do parâmetro            OPERACIONAL                        —
PCINTEGRACAOWTAPARAMETRO        VALOR VARCHAR2(4000)                     Valor do parâmetro            OPERACIONAL                        —
PCINTEGRACAOWTAPARAMETRO CODIGOFILIAL   VARCHAR2(80)                Código filial vinculada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*