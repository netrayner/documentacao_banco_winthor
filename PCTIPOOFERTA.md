# 📊 Tabela: PCTIPOOFERTA

### Estrutura de Colunas e Restrições

      Tabela        Coluna  Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTIPOOFERTA CODTIPOOFERTA   NUMBER(6,0)    Código do tipo da oferta    CHAVE PRIMÁRIA (PK)                        —
PCTIPOOFERTA     DESCRICAO VARCHAR2(100) Descrição do tipo da oferta            OPERACIONAL                        —
PCTIPOOFERTA    DTEXCLUSAO          DATE  Data de exclusão da oferta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*