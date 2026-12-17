# ⚙️ PACKAGE: PKG_CNPJ_VALIDATOR

**Tabelas `PC*` referenciadas:** —

### Assinaturas e Parâmetros

#### `CALCULAR_DV_CNPJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_BASE_CNPJ | IN | VARCHAR2 |

#### `COMPARAR_CNPJS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CNPJ1 | IN | VARCHAR2 |
| 2 | P_CNPJ2 | IN | VARCHAR2 |

#### `GET_RADICAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CNPJ | IN | VARCHAR2 |

#### `IS_VALID_CNPJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CNPJ | IN | VARCHAR2 |

#### `LIMPAR_CNPJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CNPJ | IN | VARCHAR2 |

#### `PKG_CNPJ_VALIDATOR`

*Sem parâmetros.*

#### `VALIDAR_CNPJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CNPJ | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
