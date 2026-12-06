# 📊 Tabela: PCROTACOMPRAC

### Estrutura de Colunas e Restrições

       Tabela           Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTACOMPRAC          CODROTA  NUMBER(10,0)                      Código da rota    CHAVE PRIMÁRIA (PK)                        —
PCROTACOMPRAC        DESCRICAO VARCHAR2(255)                   Descrição da rota            OPERACIONAL                        —
PCROTACOMPRAC CODFILIALDESTINO   VARCHAR2(2) Código da filial de destino da rota            OPERACIONAL                        —
PCROTACOMPRAC       DTEXCLUSAO          DATE          Data da inativação da rota            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*