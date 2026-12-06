# 📊 Tabela: PCSYSTAXPRODENVIADO

### Estrutura de Colunas e Restrições

             Tabela       Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSYSTAXPRODENVIADO      CODPROD   NUMBER(6,0)           Código do produto do Winthor    CHAVE PRIMÁRIA (PK)                        —
PCSYSTAXPRODENVIADO ORIGMERCTRIB   VARCHAR2(1)        Origem da Mercadoria ou Serviço    CHAVE PRIMÁRIA (PK)                        —
PCSYSTAXPRODENVIADO         ERRO   VARCHAR2(1)             RETORNO DE ERRO DO SERVIÇO            OPERACIONAL                        —
PCSYSTAXPRODENVIADO      MESSAGE VARCHAR2(200) MENSAGEM RETORNADA PELO SERVICO SYSTAX            OPERACIONAL                        —
PCSYSTAXPRODENVIADO        EXTRA VARCHAR2(200)                            ERROR EXTRA            OPERACIONAL                        —
PCSYSTAXPRODENVIADO     DT_ENVIO          DATE    DATA DE ENVIO DOS PRODUTOS A SYSTAX            OPERACIONAL                        —
PCSYSTAXPRODENVIADO    DT_INSERT          DATE             DATA DE INSERÇÃO NA TABELA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*