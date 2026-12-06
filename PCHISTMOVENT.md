# 📊 Tabela: PCHISTMOVENT

### Estrutura de Colunas e Restrições

      Tabela        Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTMOVENT     CODFILIAL  VARCHAR2(2)               Código Filial.    CHAVE PRIMÁRIA (PK)                        —
PCHISTMOVENT   NUMTRANSENT NUMBER(10,0)           Num.Trans.Entrada.    CHAVE PRIMÁRIA (PK)                        —
PCHISTMOVENT       CODPROD  NUMBER(6,0)              Código Produto.    CHAVE PRIMÁRIA (PK)                        —
PCHISTMOVENT       DTSAIDA         DATE                        Data.    CHAVE PRIMÁRIA (PK)                        —
PCHISTMOVENT        QTCONT NUMBER(20,6)                  Qt.Entrada.            OPERACIONAL                        —
PCHISTMOVENT         SALDO NUMBER(20,6)               Saldo Entrada.            OPERACIONAL                        —
PCHISTMOVENT NUMTRANSVENDA NUMBER(10,0) NUMERO DE TRANSAÇÃO DE VENDA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*