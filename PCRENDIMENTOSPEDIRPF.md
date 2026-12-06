# 📊 Tabela: PCRENDIMENTOSPEDIRPF

### Estrutura de Colunas e Restrições

              Tabela             Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRENDIMENTOSPEDIRPF         CODSERVICO  NUMBER(10,0)                      Código do serviço    CHAVE PRIMÁRIA (PK)                        —
PCRENDIMENTOSPEDIRPF  CODTIPORENDIMENTO  NUMBER(10,0)          Código natureza do rendimento CHAVE ESTRANGEIRA (FK)   PCTIPORENDIMENTOSPEDIRPF
PCRENDIMENTOSPEDIRPF       VALORBRUTONF  NUMBER(14,2)             Valor total da nota fiscal            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF VALORBASERENTENCAO  NUMBER(14,2)              Valor base de retenção IR            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF       PERCRETENCAO  NUMBER(14,2)        Percentual alíquota retenção IR            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF      VALORRETENCAO  NUMBER(14,2)                      Valor retenção IR            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF                FCI   VARCHAR2(1)         Fundo ou Clube de Investimento            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF     DECIMOTERCEIRO   VARCHAR2(1)                            13° salário            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF                RRA   VARCHAR2(1)   Rendimentos Recebidos Acumuladamente            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF        OBSERVACOES VARCHAR2(200)                   Campo de observações            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPF            ALUGUEL   VARCHAR2(1) Define se o lançamento é para aluguel.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*