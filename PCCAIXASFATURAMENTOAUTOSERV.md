# 📊 Tabela: PCCAIXASFATURAMENTOAUTOSERV

### Estrutura de Colunas e Restrições

                     Tabela           Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAIXASFATURAMENTOAUTOSERV         NUMCAIXA  NUMBER(4,0)                                     Número do caixa.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV        DESCRICAO VARCHAR2(40)                                  Descrição do caixa.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV          USUARIO VARCHAR2(10)                           Usuário do banco de dados.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV            SENHA  VARCHAR2(8)                             Senha do banco de dados.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV         ENDERECO VARCHAR2(15)                                   Endereço do caixa.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV         SENHAVNC VARCHAR2(20)                                        Senha do VNC.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV            ATIVO  VARCHAR2(1) Situação do caixa dentro do ambiente de faturamento.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV NOMESERVICOBANCO VARCHAR2(40)                   Nome do serviço do banco de dados.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV       SENHABANCO VARCHAR2(30)                             Senha do banco de dados.            OPERACIONAL                        —
PCCAIXASFATURAMENTOAUTOSERV     USUARIOBANCO VARCHAR2(30)                           Usuário do banco de dados.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*