# 📊 Tabela: PCLOGBLOQUEIOPEDVENDA

### Estrutura de Colunas e Restrições

               Tabela         Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGBLOQUEIOPEDVENDA         NUMPED NUMBER(10,0)    Número de pedido de venda.    CHAVE PRIMÁRIA (PK)                        —
PCLOGBLOQUEIOPEDVENDA           DATA         DATE   Data de inclusão do motivo.    CHAVE PRIMÁRIA (PK)                        —
PCLOGBLOQUEIOPEDVENDA      CODMOTIVO  NUMBER(6,0) Código de motivo de bloqueio.    CHAVE PRIMÁRIA (PK)                        —
PCLOGBLOQUEIOPEDVENDA CODMOTBLOQUEIO  NUMBER(8,0) Código do bloqueio comercial.            OPERACIONAL                        —
PCLOGBLOQUEIOPEDVENDA  MOTIVOPOSICAO VARCHAR2(60) Motivo do bloqueio do pedido.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*