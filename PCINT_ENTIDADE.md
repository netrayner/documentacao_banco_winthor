# 📊 Tabela: PCINT_ENTIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOINTERNO | VARCHAR2(30) | Código interno | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(60) | Razão social | OPERACIONAL | — |
| FANTASIA | VARCHAR2(60) | Fantasia | OPERACIONAL | — |
| PESSOA | VARCHAR2(1) | Tipo de Pessoa - J - Juridica ou F - Física | OPERACIONAL | — |
| CNPJ | VARCHAR2(21) | Cnpj - É obrigatório somente se a pessoa for J | OPERACIONAL | — |
| INSCRESTADUAL | VARCHAR2(40) | IEl - É obrigatório somente se a pessoa for J | OPERACIONAL | — |
| CPF | VARCHAR2(30) | CPF - É obrigatório somente se a pessoa for F | OPERACIONAL | — |
| RG | VARCHAR2(20) | RG - É obrigatório somente se a pessoa for F | OPERACIONAL | — |
| TIPOENTIDADE | VARCHAR2(1) | Tipo da Entidade, Fornecedor — F e Cliente - C | OPERACIONAL | — |
| INSCRICAOSUFRAMA | VARCHAR2(9) | Inscrição suframa da entidade | OPERACIONAL | — |
| CNPJDEPOSITANTE | VARCHAR2(20) | Cnpj do depositante que a entidade pertence | OPERACIONAL | — |
| CEP | VARCHAR2(18) | Cep do endereço | OPERACIONAL | — |
| ENDERECO | VARCHAR2(100) | Endereço da entidade | OPERACIONAL | — |
| NUMERO | VARCHAR2(20) | Número do endereço | OPERACIONAL | — |
| BAIRRO | VARCHAR2(100) | Bairro do endereço | OPERACIONAL | — |
| CIDADE | VARCHAR2(60) | Cidade do endereço | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado do endereço | OPERACIONAL | — |
| PAIS | VARCHAR2(40) | Pais do endereço | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(50) | Complemento do endereço | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone da entidade | OPERACIONAL | — |
| CODIGOWMS | VARCHAR2(3) | Código da Entidade de Entrega no WMS | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| CNPJTRANSPORTADORA | VARCHAR2(20) | CNPJ da principal transportadora do cliente | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da praça do cliente | OPERACIONAL | — |
| PRACA | VARCHAR2(60) | Descrição da praça do cliente | OPERACIONAL | — |
| PRAZOMINVALIDADELOTE | NUMBER(4,0) | Prazo mínimo de valida de lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
