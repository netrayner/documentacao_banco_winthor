# 📊 Tabela: PCDEPTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEPTO | NUMBER(6,0) | Código ¿ Identificação do departamento | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(25) | Descrição | OPERACIONAL | — |
| PERCPARTVENDAPREV | NUMBER(8,4) | Percpartvendaprev | OPERACIONAL | — |
| PERCMARGEMPREV | NUMBER(8,4) | Percmargemprev | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo mercadoria | OPERACIONAL | — |
| EMITEQTUNIT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAINVGERAL | VARCHAR2(1) | Departamento - atualizar inventário geral | OPERACIONAL | — |
| MARGEMPREVISTA | NUMBER(6,2) | % de margem prevista padrão de lucratividade | OPERACIONAL | — |
| REFERENCIA | VARCHAR2(20) | Referência | OPERACIONAL | — |
| PERDESCMAXIDEAL | NUMBER(10,2) | % Desconto máximo ideal | OPERACIONAL | — |
| PERDESCMAXPOSSIVEL | NUMBER(10,2) | % Desconto máximo possível | OPERACIONAL | — |
| PERDESCMAXAVISTA | NUMBER(10,2) | % Desconto máximo venda a vista | OPERACIONAL | — |
| PERCCOMGARANTIDA | NUMBER(10,2) | % Comissão mínima garantida | OPERACIONAL | — |
| IDINTEGRACAOCIASHOP | VARCHAR2(250) | Referência do departamento no E-commerce CiaShop | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | Identifica se o produto será enviado ao e-commerce | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| CODCAMPLOMADEE | VARCHAR2(200) | Código da Campanha | OPERACIONAL | — |
| CODADWORDS | VARCHAR2(200) | Código de Remarketing | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Ativo | OPERACIONAL | — |
| DESCRICAOECOMMERCE | VARCHAR2(200) | Descrição do e-commerce | OPERACIONAL | — |
| TITULO | VARCHAR2(200) | Titulo | OPERACIONAL | — |
| CODDEPTOPRINC | NUMBER(6,0) | Código do departamento principal | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | DATA ALTERACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
