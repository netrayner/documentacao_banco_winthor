# 📊 Tabela: PCINTEGRACAOFRETEBRAS

### Estrutura de Colunas e Restrições

               Tabela       Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOFRETEBRAS       NUMPED NUMBER(10,0)                              Número do pedido            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS       NUMCAR NUMBER(10,0)                        Número do carregamento            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS  IDFRETEBRAS VARCHAR2(30) Identicador do frete retornado pela Fretebras            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS       FILIAL  VARCHAR2(2)                 Filial do carregamento/pedido            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS     SITUACAO VARCHAR2(30)                    Status do anúncio do frete            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS    DTCRIACAO         DATE          Data de criação  do anúncio do frete            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS DTVENCIMENTO         DATE       Data do vencimento  do anúncio do frete            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS   DTEXCLUSAO         DATE          Data da exclusão do anúncio do frete            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS    IDUSUARIO NUMBER(10,0)                 Identicador do usuário do WTA            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS  IDMOTORISTA NUMBER(10,0)       Identificador do motorista concretizado            OPERACIONAL                        —
PCINTEGRACAOFRETEBRAS    IDVEICULO NUMBER(12,0)           Idenficador do veículo concretizado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*