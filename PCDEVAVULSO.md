# 📊 Tabela: PCDEVAVULSO

### Estrutura de Colunas e Restrições

     Tabela          Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEVAVULSO   NUMTRANSVENDA  NUMBER(10,0)       Indica o número da transação de saída.            OPERACIONAL                        —
PCDEVAVULSO     NUMTRANSENT  NUMBER(10,0)     Indica o número da transação de entrada.            OPERACIONAL                        —
PCDEVAVULSO         NUMNOTA  NUMBER(10,0)              Indica o número da nota fiscal.            OPERACIONAL                        —
PCDEVAVULSO           SERIE   VARCHAR2(3)               Indica a serie da nota fiscal.            OPERACIONAL                        —
PCDEVAVULSO       DTEMISSAO          DATE     Indica a data de emissão da nota fiscal.            OPERACIONAL                        —
PCDEVAVULSO        CHAVENFE  VARCHAR2(45)          Chave NFe da nota fiscal de entrada            OPERACIONAL                        —
PCDEVAVULSO          MODELO   VARCHAR2(2)                      Modelo da NF de entrada            OPERACIONAL                        —
PCDEVAVULSO         CODPAIS   NUMBER(6,0)              Código de identificação do país            OPERACIONAL                        —
PCDEVAVULSO   CNPJCPFFORNEC  VARCHAR2(18)                       CNPJ ou CPF fornecedor            OPERACIONAL                        —
PCDEVAVULSO    INSCESTADUAL  VARCHAR2(14)             Inscrição Estadual do fornecedor            OPERACIONAL                        —
PCDEVAVULSO          CODMUN   VARCHAR2(7)   Código do município conforme a tabela IBGE            OPERACIONAL                        —
PCDEVAVULSO     INSCSUFRAMA   VARCHAR2(9) Número de inscrição do fornecedor na SUFRAMA            OPERACIONAL                        —
PCDEVAVULSO  ENDERECOFORNEC  VARCHAR2(60)              Logradouro e endereço do imóvel            OPERACIONAL                        —
PCDEVAVULSO NUMIMOVELFORNEC  VARCHAR2(10)                             Número do imóvel            OPERACIONAL                        —
PCDEVAVULSO  COMPLENDFORNEC  VARCHAR2(60)             Dados complementares do endereço            OPERACIONAL                        —
PCDEVAVULSO    BAIRROFORNEC  VARCHAR2(60)          Bairro em que o imóvel está situado            OPERACIONAL                        —
PCDEVAVULSO      NOMEFORNEC VARCHAR2(100)    Nome pessoal ou empresarial do fornecedor            OPERACIONAL                        —
PCDEVAVULSO       CODFORNEC   VARCHAR2(6)        Código de identificação do fornecedor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*