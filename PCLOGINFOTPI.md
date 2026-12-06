# 📊 Tabela: PCLOGINFOTPI

### Estrutura de Colunas e Restrições

      Tabela               Coluna  Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGINFOTPI   NUMTRANSPAGDIGITAL  VARCHAR2(50)                 Número identificador da transação    CHAVE PRIMÁRIA (PK)                        —
PCLOGINFOTPI           DTCADASTRO          DATE                      Data do cadastro do registro            OPERACIONAL                        —
PCLOGINFOTPI        DTATUALIZACAO          DATE                     Data da alteração do registro            OPERACIONAL                        —
PCLOGINFOTPI DTINICARTEIRADIGITAL          DATE    Data do inicio da consulta da carteira digital            OPERACIONAL                        —
PCLOGINFOTPI DTFIMCARTEIRADIGITAL          DATE       Data do fim da consulta da carteira digital            OPERACIONAL                        —
PCLOGINFOTPI   DTINIGERACAOQRCODE          DATE  Data de inicio da geração dos dados de pagamento            OPERACIONAL                        —
PCLOGINFOTPI   DTFIMGERACAOQRCODE          DATE      Data do fim da geração do dados de pagamento            OPERACIONAL                        —
PCLOGINFOTPI DTINISTATUSPAGAMENTO          DATE Data do inicio da consulta do status de pagamento            OPERACIONAL                        —
PCLOGINFOTPI DTFIMSTATUSPAGAMENTO          DATE    Data do fim da consulta do status de pagamento            OPERACIONAL                        —
PCLOGINFOTPI            CODROTINA  NUMBER(22,0)                                  Código da rotina            OPERACIONAL                        —
PCLOGINFOTPI           OBSERVACAO VARCHAR2(500)                         Observações gerais do log            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*