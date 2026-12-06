# 📊 Tabela: PCTRIBENTRADAIMP

### Estrutura de Colunas e Restrições

          Tabela                 Coluna  Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBENTRADAIMP                    NCM  VARCHAR2(15)                  Código NCM da mercadoria de importação.    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTRADAIMP              CODFILIAL   VARCHAR2(2)  Código da Filial que recebe a mercadoria de importação.    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTRADAIMP                CODPAIS  NUMBER(10,0)    Código do País de Origem da mercadoria de importação.    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTRADAIMP              CODFIGURA   NUMBER(8,0) Código da Figura Tributária da mercadoria de importação.            OPERACIONAL                        —
PCTRIBENTRADAIMP    APLICREDBASEIVAPLIQ   VARCHAR2(1)                   Aplicar redução base IVA preço liquido            OPERACIONAL                        —
PCTRIBENTRADAIMP APLICREDBASEIVAPLIQBCR   VARCHAR2(1)               Aplicar redução base IVA preço liquido BCR            OPERACIONAL                        —
PCTRIBENTRADAIMP       CODTRIBPISCOFINS   NUMBER(4,0)   Código da figura tributária para cálculo do PIS/COFINS            OPERACIONAL                        —
PCTRIBENTRADAIMP    CODEXCECAOPISCOFINS   NUMBER(6,0)                             Código da exceção PIS/COFINS CHAVE ESTRANGEIRA (FK)              PCEXPISCOFINS
PCTRIBENTRADAIMP               CODPORTO  NUMBER(10,0)                                          CÓdigo do porto    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTRADAIMP                    OBS VARCHAR2(200)                                    Observação Tributação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*