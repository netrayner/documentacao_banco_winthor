# 📊 Tabela: PCCISPARQANT

### Estrutura de Colunas e Restrições

      Tabela                       Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCISPARQANT                     CNPJCISP VARCHAR2(20)                  CNPJ ou CPF do cliente cadastrado.    CHAVE PRIMÁRIA (PK)                        —
PCCISPARQANT                         DATA         DATE                Data que foi gerado o ultimo arquivo            OPERACIONAL                        —
PCCISPARQANT               DTULTIMACOMPRA         DATE                    Data da Ultima Compra do Cliente            OPERACIONAL                        —
PCCISPARQANT            VALORULTIMACOMPRA NUMBER(12,2)                              Valor da Ultima Compra            OPERACIONAL                        —
PCCISPARQANT             VALORDEBITOATUAL NUMBER(12,2)         Valor do Débito atual do cliente na empresa            OPERACIONAL                        —
PCCISPARQANT              VLDEBITOAVENCER NUMBER(12,2)       Valor do Débito atual de titulos não vencidos            OPERACIONAL                        —
PCCISPARQANT        MEDIAPONDERADAAVENCER NUMBER(12,2)                Média Ponderada dos titulos a vencer            OPERACIONAL                        —
PCCISPARQANT             PRAZOMEDIOVENDAS NUMBER(12,2)                              Prazo médio das vendas            OPERACIONAL                        —
PCCISPARQANT        VLDEBITOVENCMAIS5DIAS NUMBER(12,2)                Valor dos Débitos Venc a + de 5 dias            OPERACIONAL                        —
PCCISPARQANT  MEDIAPONDERADAVENCMAIS5DIAS NUMBER(12,2)  Média Ponderada dos titulos vencidos a + de 5 dias            OPERACIONAL                        —
PCCISPARQANT       VLDEBITOVENCMAIS15DIAS NUMBER(12,2)               Valor dos Débitos Venc a + de 15 dias            OPERACIONAL                        —
PCCISPARQANT MEDIAPONDERADAVENCMAIS15DIAS NUMBER(12,2) Média Ponderada dos titulos vencidos a + de 15 dias            OPERACIONAL                        —
PCCISPARQANT       VLDEBITOVENCMAIS30DIAS NUMBER(12,2)               Valor dos Débitos Venc a + de 30 dias            OPERACIONAL                        —
PCCISPARQANT             VLPAGOMESPASSADO NUMBER(12,2)              Valor Pago pelo cliente no Mês Passado            OPERACIONAL                        —
PCCISPARQANT             DTMAIORACUMULADO         DATE         Data que o cliente teve maior saldo Devedor            OPERACIONAL                        —
PCCISPARQANT          VALORMAIORACUMULADO NUMBER(12,2)     Maior Valor que o Cliente teve de saldo Devedor            OPERACIONAL                        —
PCCISPARQANT     MEDIAPONDERADAATRASOPAGO NUMBER(12,2)             Média ponderada de pagamentos atrasados            OPERACIONAL                        —
PCCISPARQANT             MEDIAARITMETPAGO NUMBER(12,2)                      Média Aritmética de Pagamentos            OPERACIONAL                        —
PCCISPARQANT MEDIAPONDERADAVENCMAIS30DIAS NUMBER(12,2) Média Ponderada dos titulos vencidos a + de 30 dias            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*