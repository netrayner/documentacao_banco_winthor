# 📊 Tabela: PCMEIOSPAGTO

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMEIOSPAGTO      CODFILIAL  VARCHAR2(2) Código da filial do meio de pagamento.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO       NUMCAIXA  NUMBER(4,0)                       Número do caixa.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO NUMCAIXAFISCAL  NUMBER(4,0)     Número do emissor de cupom fiscal.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO         CODCOB  VARCHAR2(4)                    Código de cobrança.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO           DATA         DATE                        Data da compra.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO        TIPODOC VARCHAR2(30)                     Tipo de documento.    CHAVE PRIMÁRIA (PK)                        —
PCMEIOSPAGTO          VALOR NUMBER(12,2)           Valor da forma de pagamento.            OPERACIONAL                        —
PCMEIOSPAGTO       EXPORTOU  VARCHAR2(1)                             Exportado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*