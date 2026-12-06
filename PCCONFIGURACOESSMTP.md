# 📊 Tabela: PCCONFIGURACOESSMTP

### Estrutura de Colunas e Restrições

             Tabela            Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGURACOESSMTP            CODIGO  NUMBER(10,0)                   Identificador único para a configuração    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGURACOESSMTP          HOSTSMTP VARCHAR2(100)                                              Host de SMTP            OPERACIONAL                        —
PCCONFIGURACOESSMTP         PORTASMTP  NUMBER(10,0)                                    Porta do servidor SMTP            OPERACIONAL                        —
PCCONFIGURACOESSMTP        SENHAEMAIL VARCHAR2(100)                         Senha de usuario do servidor SMTP            OPERACIONAL                        —
PCCONFIGURACOESSMTP      USUARIOEMAIL VARCHAR2(100)                                  Usuario do servidor SMTP            OPERACIONAL                        —
PCCONFIGURACOESSMTP      DOMINIOEMAIL VARCHAR2(100)                               Dominio para envio de email            OPERACIONAL                        —
PCCONFIGURACOESSMTP        EMAILCOPIA VARCHAR2(100)                     Endereço de email para envio de copia            OPERACIONAL                        —
PCCONFIGURACOESSMTP     EMAILRESPOSTA VARCHAR2(100)                           Endereço de email para resposta            OPERACIONAL                        —
PCCONFIGURACOESSMTP    EMAILREMETENTE VARCHAR2(100)                               Endereço de email remetente            OPERACIONAL                        —
PCCONFIGURACOESSMTP     NOMEREMETENTE VARCHAR2(100)                                Nome do remetente do email            OPERACIONAL                        —
PCCONFIGURACOESSMTP         ATIVARSSL   VARCHAR2(1)                       Ativar SSL para configuraçao S ou N            OPERACIONAL                        —
PCCONFIGURACOESSMTP         ATIVARTLS   VARCHAR2(1)                       Ativar TLS para configuraçao S ou N            OPERACIONAL                        —
PCCONFIGURACOESSMTP CONFIG_IMPORTACAO   VARCHAR2(1)         Indica com S ou N se a configuração foi importada            OPERACIONAL                        —
PCCONFIGURACOESSMTP    CONFIG_DEFAULT   VARCHAR2(1) Indica com S ou N se a configuração é a padrão para envio            OPERACIONAL                        —
PCCONFIGURACOESSMTP      CONFIG_ATIVO   VARCHAR2(1) Indica com S ou N se a configuração está em funcionamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*