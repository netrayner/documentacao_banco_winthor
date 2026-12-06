# 📊 Tabela: PCPRODUTPICKING

### Estrutura de Colunas e Restrições

         Tabela         Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTPICKING        CODPROD  NUMBER(6,0)                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTPICKING      CODFILIAL  VARCHAR2(2)                     Indica o código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTPICKING    CODENDERECO NUMBER(10,0)                                            Sem descrição            OPERACIONAL                        —
PCPRODUTPICKING           TIPO  VARCHAR2(1)                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTPICKING     CAPACIDADE  NUMBER(8,2)                                            Sem descrição            OPERACIONAL                        —
PCPRODUTPICKING PONTOREPOSICAO  NUMBER(8,2)                                            Sem descrição            OPERACIONAL                        —
PCPRODUTPICKING  TIPOESTRUTURA  NUMBER(3,0)                                            Sem descrição            OPERACIONAL                        —
PCPRODUTPICKING   TIPOENDERECO  NUMBER(2,0)                                            Sem descrição            OPERACIONAL                        —
PCPRODUTPICKING CODENDERECOPTL VARCHAR2(15) Código do endereço de estoque Picking To Light            OPERACIONAL                        —
PCPRODUTPICKING     DTMXSALTER         DATE                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*