# 📊 Tabela: PCINTEGRACAOWTAC

### Estrutura de Colunas e Restrições

          Tabela            Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWTAC                ID       NUMBER                                 Código integração            OPERACIONAL                        —
PCINTEGRACAOWTAC           SERVICO VARCHAR2(80)                      Serviço Integraçaõ utilizado            OPERACIONAL                        —
PCINTEGRACAOWTAC            VERSAO VARCHAR2(80)                                 Versão Integração            OPERACIONAL                        —
PCINTEGRACAOWTAC        CODIGOFILA VARCHAR2(80)                            Codigo Fila integracao            OPERACIONAL                        —
PCINTEGRACAOWTAC CODIGORETORNOFILA VARCHAR2(80)                    Codigo Retorno Fila Integração            OPERACIONAL                        —
PCINTEGRACAOWTAC            STATUS       NUMBER                                 Status Integração            OPERACIONAL                        —
PCINTEGRACAOWTAC              NOME VARCHAR2(80)                                   Nome Integração            OPERACIONAL                        —
PCINTEGRACAOWTAC             ATIVO  VARCHAR2(1) Campo referente se a integração está ativa ou não            OPERACIONAL                        —
PCINTEGRACAOWTAC  CODIGOINTEGRACAO  NUMBER(4,0)            Identificação do código da integração             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*