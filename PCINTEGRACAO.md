# 📊 Tabela: PCINTEGRACAO

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAO         CODIGO  NUMBER(4,0)                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAO      DESCRICAO VARCHAR2(80)                                                       Sem descrição            OPERACIONAL                        —
PCINTEGRACAO    NOMEARQUIVO VARCHAR2(80)                                                       Sem descrição            OPERACIONAL                        —
PCINTEGRACAO USADESCNOMEARQ  VARCHAR2(1)                      Indica descrição do nome do arquivo.            OPERACIONAL                        —
PCINTEGRACAO        CONCATE VARCHAR2(20) Indica a máscara que será concatenada ao nome do arquivo.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*