# 📊 Tabela: PCPLPAGRESTRICAO

### Estrutura de Colunas e Restrições

          Tabela        Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPLPAGRESTRICAO      CODPLPAG  NUMBER(4,0)            Código do plano de pagamento    CHAVE PRIMÁRIA (PK)                        —
PCPLPAGRESTRICAO  CODRESTRICAO  NUMBER(9,0)                     Código da restrição    CHAVE PRIMÁRIA (PK)                        —
PCPLPAGRESTRICAO TIPORESTRICAO  VARCHAR2(2) Tipo da restrição do plano de pagamento    CHAVE PRIMÁRIA (PK)                        —
PCPLPAGRESTRICAO    DTMXSALTER         DATE                                     Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*