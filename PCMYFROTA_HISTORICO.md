# 📊 Tabela: PCMYFROTA_HISTORICO

### Estrutura de Colunas e Restrições

             Tabela              Coluna   Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMYFROTA_HISTORICO          DATAEVENTO           DATE                   Data do registro            OPERACIONAL                        —
PCMYFROTA_HISTORICO            MENSAGEM VARCHAR2(4000)              Mesagem da integração            OPERACIONAL                        —
PCMYFROTA_HISTORICO              STATUS   VARCHAR2(20)            Status do processamento            OPERACIONAL                        —
PCMYFROTA_HISTORICO              EVENTO   VARCHAR2(11)   Qual evento, enviado ou recebido            OPERACIONAL                        —
PCMYFROTA_HISTORICO IDINTEGRACAOMYFROTA            RAW Chave de integração do com myfrota            OPERACIONAL                        —
PCMYFROTA_HISTORICO            ENTIDADE   VARCHAR2(20)       Serviço que gerou o registro            OPERACIONAL                        —
PCMYFROTA_HISTORICO               DADOS           CLOB                                Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*