# 📊 Tabela: PCMOVINSERVIVEL

### Estrutura de Colunas e Restrições

         Tabela                 Coluna Tipo/Tamanho                                                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVINSERVIVEL       CODMOVINSERVIVEL  NUMBER(6,0)                                                               Código sequencial para identificação de movimento de inservível    CHAVE PRIMÁRIA (PK)                        —
PCMOVINSERVIVEL CODMOVINSERVIVELORIGEM  NUMBER(6,0)                                    Código do movimento de origem identifica as movimentações referentes a um débito existente            OPERACIONAL                        —
PCMOVINSERVIVEL                 CODCLI  NUMBER(6,0)                                                                                            Código de identificação de cliente            OPERACIONAL                        —
PCMOVINSERVIVEL              CODFILIAL  VARCHAR2(2)                                                                                             Código de identificação de filial            OPERACIONAL                        —
PCMOVINSERVIVEL                CODPROD  NUMBER(6,0)                                                                                            Código de identificação do produto            OPERACIONAL                        —
PCMOVINSERVIVEL                 NUMPED NUMBER(10,0)                                                                                             Código de identificação do pedido            OPERACIONAL                        —
PCMOVINSERVIVEL             DTINCLUSAO         DATE                                                                                                  Data de inclusão do registro            OPERACIONAL                        —
PCMOVINSERVIVEL             DTVALIDADE         DATE                                                                           Data de validade somente quando for registro débito            OPERACIONAL                        —
PCMOVINSERVIVEL                SALDOKG NUMBER(12,6)                                                            Saldo de Carcaça em (KG): Caso tenha desconto em carcaça no pedido            OPERACIONAL                        —
PCMOVINSERVIVEL                SALDOVL NUMBER(18,6)                                                        Saldo de Carcaça em Valor R$: Caso tenha desconto em carcaça no pedido            OPERACIONAL                        —
PCMOVINSERVIVEL             DTEXCLUSAO         DATE                                                                                                       Data da exclusão lógica            OPERACIONAL                        —
PCMOVINSERVIVEL                 STATUS  VARCHAR2(2)                                                                                                        Status da movimentação            OPERACIONAL                        —
PCMOVINSERVIVEL          TIPOMOVIMENTO  VARCHAR2(3) Tipo de movimentação realizada, DDC = Débito desconto carcaça, CDC = Credito desconto carcaça, CCR = Credito contas a receber            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*