# 📊 Tabela: PCREGISTROINTEGRACOESWMSSAAS

### Estrutura de Colunas e Restrições

                      Tabela           Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREGISTROINTEGRACOESWMSSAAS             DATA          DATE                        Data de integração            OPERACIONAL                        —
PCREGISTROINTEGRACOESWMSSAAS  NUMERODOCUMENTO  NUMBER(15,0)                       Numero do documento            OPERACIONAL                        —
PCREGISTROINTEGRACOESWMSSAAS             TIPO  VARCHAR2(40)                         Tipo de Documento            OPERACIONAL                        —
PCREGISTROINTEGRACOESWMSSAAS        CODFILIAL   VARCHAR2(2)               Código da filial no Winthor            OPERACIONAL                        —
PCREGISTROINTEGRACOESWMSSAAS CODFILIALWMSSAAS   VARCHAR2(2)      Código da filial destino no WMS Saas            OPERACIONAL                        —
PCREGISTROINTEGRACOESWMSSAAS              API VARCHAR2(300) Descrição da api utilizada nesse processo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*