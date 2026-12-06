# 📊 Tabela: PCFIGURATRIBIPI

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFIGURATRIBIPI      CODFIGURAIPI  NUMBER(8,0)                   Código da figura tributária.    CHAVE PRIMÁRIA (PK)                        —
PCFIGURATRIBIPI         DESCRICAO VARCHAR2(50)                Descrição da figura tributaria.            OPERACIONAL                        —
PCFIGURATRIBIPI  CODSITTRIBIPIENT  NUMBER(3,0)                      Cód.Sit.Trib.IPI Entrada.            OPERACIONAL                        —
PCFIGURATRIBIPI CODSITTRIBIPISAID  NUMBER(3,0)                        Cód.Sit.Trib.IPI Saída.            OPERACIONAL                        —
PCFIGURATRIBIPI  GERABASEALIQZERO  VARCHAR2(1) Gerar Base de Cálculo do IPI com Aliquota Zero            OPERACIONAL                        —
PCFIGURATRIBIPI     CODENQENTRADA  VARCHAR2(3)                                            Sem descrição            OPERACIONAL                        —
PCFIGURATRIBIPI       CODENQSAIDA  VARCHAR2(3)                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*