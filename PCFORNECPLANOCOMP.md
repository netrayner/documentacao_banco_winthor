# 📊 Tabela: PCFORNECPLANOCOMP

### Estrutura de Colunas e Restrições

           Tabela       Coluna Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECPLANOCOMP    CODFORNEC  NUMBER(6,0)                                            Código do fornecedor    CHAVE PRIMÁRIA (PK)                   PCFORNEC
PCFORNECPLANOCOMP CODCOMPRADOR  NUMBER(8,0)                                             Código do comprador    CHAVE PRIMÁRIA (PK)                        —
PCFORNECPLANOCOMP   CODPARCELA  NUMBER(6,0)                                               Código da parcela    CHAVE PRIMÁRIA (PK)                        —
PCFORNECPLANOCOMP     PRAZOMIN  NUMBER(4,0) Prazo mínimo pagamento aceito no pedido de compra por comprador            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*