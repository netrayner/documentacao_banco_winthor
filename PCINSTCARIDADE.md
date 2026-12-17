# 📊 Tabela: PCINSTCARIDADE

> **Descrição (Oracle):** Tabela para cadastro de instituições de caridade para doação de troco via TEF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODINSTDOACAOTEF | NUMBER(6,0) | Código da Instituição para doação via troco TEF | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor vinculado a Instituição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial para lançamento de valores | OPERACIONAL | — |
| NOME | VARCHAR2(100) | Nome da Instituição para doação | OPERACIONAL | — |
| CGC | VARCHAR2(18) | Numero do CPF ou do CNPJ da Instituição | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo da Instituição Física ou Jurídica | OPERACIONAL | — |
| ENDER | VARCHAR2(150) | Endereço da Instituição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(100) | Bairro da Instituição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da Cidade da Instituição que contém o Código do IBGE | OPERACIONAL | — |
| IE | VARCHAR2(15) | Inscrição Estadual da Instituição | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Numero do Telefone de Contato da Instituição | OPERACIONAL | — |
| DEBITARTAXA | VARCHAR2(1) | Se a taxa administrativa do cartão será descontada do valor doado. S/N | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Situação ativa do cadastro da Instituição, S = Ativo, N = Inativo | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro da Instituição | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração do cadastro da Instituição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário ultima alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
