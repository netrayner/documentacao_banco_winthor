# ⚙️ PACKAGE: PKG_PROCESSOS_FISCAIS

**Tabelas `PC*` referenciadas:** [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md)

### Comentários do Código (Oracle)

```text
Este objeto tem por objetivo unificar e facilitar a manutenibiliadade das várias funções
fiscais, que NÃO influenciam diretamente no preço da mercadoria, além de validar pontos
específicos do sistema, como cadastro de produto e tributação
types ----------------------------------
Método que realiza todas as chamadas de objetos fiscais, calculos e afins, em um único
local para NOTAS de SAIDA
local para NOTAS de ENTRADA
local para CONHECIMENTO DE TRANSPORTE de SAIDA
Método que faz a validação completa do cadastro de produtos, deve ser chamado antes de
gravar alterações/inclusções de produto na rotina 203
Método que faz a validação completa da tributação de venda, deve ser chamado antes de
gravar alterações/inclusoções na rotina 514
```

### Assinaturas e Parâmetros

#### `PKG_PROCESSOS_FISCAIS`

*Sem parâmetros.*

#### `PROCESSAR_CT_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |

#### `PROCESSAR_NF_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_CODCONT | IN | NUMBER |

#### `PROCESSAR_NF_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_PREFAT | IN | VARCHAR2 |

#### `VALIDAR_CADASTRO_PRODUTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODPROD | IN | NUMBER |

#### `VALIDAR_CADASTRO_TRIBUT_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODST | IN | NUMBER |

#### `VALIDAR_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | V_ICMS | IN | PL/SQL RECORD |

#### `VALIDAR_NOTA_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_CODCONT | IN | NUMBER |

#### `VALIDAR_NOTA_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_PREFAT | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
