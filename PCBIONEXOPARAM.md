# 📊 Tabela: PCBIONEXOPARAM

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                                                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBIONEXOPARAM             USUARIOWS VARCHAR2(100)               Esta coluna armazena o usuário que será utilizado na comunicação com o webservice da Bioinexo            OPERACIONAL                        —
PCBIONEXOPARAM               SENHAWS VARCHAR2(100)                 Esta coluna armazena a senha que será utilizado na comunicação com o webservice da Bioinexo            OPERACIONAL                        —
PCBIONEXOPARAM                 URLWS VARCHAR2(200)                   Esta coluna armazena a URL que será utilizado na comunicação com o webservice da Bioinexo            OPERACIONAL                        —
PCBIONEXOPARAM           ULTTOKEMPDC  NUMBER(10,0)                                                                                          Token de validação            OPERACIONAL                        —
PCBIONEXOPARAM           ULTTOKEMWJC  NUMBER(10,0)                                                                                          Token de validação            OPERACIONAL                        —
PCBIONEXOPARAM               CODUSUR   NUMBER(4,0)                   Esta coluna armazena o RCA que será utilizado na comunicação com o webservice da Bioinexo            OPERACIONAL                        —
PCBIONEXOPARAM       MOSTRARIMPOSTOS   VARCHAR2(1) Esta coluna determina se será apresentado ao usuário da rotina os impostos dos produtos contidos na cotação            OPERACIONAL                        —
PCBIONEXOPARAM           MEDICAMENTO   VARCHAR2(1)                                                  Esta coluna determina se o produto é ou não um medicamento            OPERACIONAL                        —
PCBIONEXOPARAM UTILIZAFATORCONVERSAO   VARCHAR2(1)                               Esta coluna informa se o produto utilizará o fator de convesão para a Bionexo            OPERACIONAL                        —
PCBIONEXOPARAM      PRAZOENTREGADIAS   NUMBER(5,0)                                                      Esta coluna armazena o prazo para entrega dos produtos            OPERACIONAL                        —
PCBIONEXOPARAM     VLRFATURAMENTOMIN   NUMBER(8,2)                Esta coluna armazena o valor mínimo aceito pela distribuição para faturamento de uma cotação            OPERACIONAL                        —
PCBIONEXOPARAM              CODPRACA   NUMBER(4,0)                             Esta coluna determina o código da praça que será utilizado no pedido da cotação            OPERACIONAL                        —
PCBIONEXOPARAM        INCLUIRCLIAUTO   VARCHAR2(1)                           Esta coluna determina se o cliente da cotação será incluso ou não automaticamente            OPERACIONAL                        —
PCBIONEXOPARAM      NUMDECIMAISVENDA   NUMBER(4,0)                                    Esta coluna determina o número de casas decimais aceitas pela integração            OPERACIONAL                        —
PCBIONEXOPARAM        FORMAPAGAMENTO  NUMBER(10,0)                                                            Forma de pagamento a ser utilizada na integração            OPERACIONAL                        —
PCBIONEXOPARAM             TIPOFRETE   VARCHAR2(3)                                                                      Tipo de frente utilizado na integração            OPERACIONAL                        —
PCBIONEXOPARAM QTDEDIASVALIDPROPOSTA   NUMBER(5,0)                            Esta coluna determina a quantidade de dias aceito na proposta/retorno da cotação            OPERACIONAL                        —
PCBIONEXOPARAM             CODFILIAL   VARCHAR2(2)                                                                  Código da filial do parâmetro, obrigatório    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOPARAM     DESCINTERMEDIADOR  VARCHAR2(60)                                                                                     Descrição Intermediador            OPERACIONAL                        —
PCBIONEXOPARAM     CNPJINTERMEDIADOR  VARCHAR2(20)                                                                                          CNPJ Intermediador            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*