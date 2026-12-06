# 📊 Tabela: PCCOBSEFAZ

### Estrutura de Colunas e Restrições

    Tabela      Coluna  Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOBSEFAZ CODCOBSEFAZ   VARCHAR2(4)                            Código de cobrança da SEFAZ    CHAVE PRIMÁRIA (PK)                        —
PCCOBSEFAZ   DESCRICAO VARCHAR2(100)                         Descrição da cobrança da SEFAZ            OPERACIONAL                        —
PCCOBSEFAZ       ATIVO   VARCHAR2(1) Define se o tipo de cobrança ainda esta ativo na Sefaz            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*