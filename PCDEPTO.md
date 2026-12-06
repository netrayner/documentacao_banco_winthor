# 📊 Tabela: PCDEPTO

### Estrutura de Colunas e Restrições

 Tabela              Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEPTO             CODEPTO   NUMBER(6,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDEPTO           DESCRICAO  VARCHAR2(25)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO   PERCPARTVENDAPREV   NUMBER(8,4)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO      PERCMARGEMPREV   NUMBER(8,4)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO            TIPOMERC   VARCHAR2(2)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO         EMITEQTUNIT   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO    ATUALIZAINVGERAL   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO      MARGEMPREVISTA   NUMBER(6,2)       % de margem prevista padrão de lucratividade            OPERACIONAL                        —
PCDEPTO          REFERENCIA  VARCHAR2(20)                                         Referência            OPERACIONAL                        —
PCDEPTO     PERDESCMAXIDEAL  NUMBER(10,2)                            % Desconto máximo ideal            OPERACIONAL                        —
PCDEPTO  PERDESCMAXPOSSIVEL  NUMBER(10,2)                         % Desconto máximo possível            OPERACIONAL                        —
PCDEPTO    PERDESCMAXAVISTA  NUMBER(10,2)                    % Desconto máximo venda a vista            OPERACIONAL                        —
PCDEPTO    PERCCOMGARANTIDA  NUMBER(10,2)                        % Comissão mínima garantida            OPERACIONAL                        —
PCDEPTO IDINTEGRACAOCIASHOP VARCHAR2(250)   Referência do departamento no E-commerce CiaShop            OPERACIONAL                        —
PCDEPTO      ENVIAECOMMERCE   VARCHAR2(1) Identifica se o produto será enviado ao e-commerce            OPERACIONAL                        —
PCDEPTO          DTULTALTER          DATE                           Data da ultima alteração            OPERACIONAL                        —
PCDEPTO      CODCAMPLOMADEE VARCHAR2(200)                                 Código da Campanha            OPERACIONAL                        —
PCDEPTO          CODADWORDS VARCHAR2(200)                              Código de Remarketing            OPERACIONAL                        —
PCDEPTO               ATIVO   VARCHAR2(1)                                              Ativo            OPERACIONAL                        —
PCDEPTO  DESCRICAOECOMMERCE VARCHAR2(200)                            Descrição do e-commerce            OPERACIONAL                        —
PCDEPTO              TITULO VARCHAR2(200)                                             Titulo            OPERACIONAL                        —
PCDEPTO       CODDEPTOPRINC   NUMBER(6,0)                   Código do departamento principal            OPERACIONAL                        —
PCDEPTO          DTCADASTRO          DATE                                   Data de cadastro            OPERACIONAL                        —
PCDEPTO          DTMXSALTER          DATE                                                Sem descrição            OPERACIONAL                        —
PCDEPTO              STATUS   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCDEPTO           DTALTERC5  TIMESTAMP(6)                                     DATA ALTERACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*