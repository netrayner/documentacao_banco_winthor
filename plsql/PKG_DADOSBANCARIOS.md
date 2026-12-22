# ⚙️ PACKAGE: PKG_DADOSBANCARIOS

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCINTEGRACAOTGI](../tables/outros/PCINTEGRACAOTGI.md), [PCPREST](../tables/financeiro/PCPREST.md)

### Assinaturas e Parâmetros

#### `F_LERPROXIMONOSSONUMERO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PN_CODBANCO | IN | NUMBER |
| 2 | PS_MSGERRO | OUT | VARCHAR2 |

#### `PKG_DADOSBANCARIOS`

*Sem parâmetros.*

#### `P_GERADADOSBANCARIOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PS_CODFILIAL | IN | VARCHAR2 |
| 2 | PS_CODCOBRANCA | IN | VARCHAR2 |
| 3 | PN_CODBANCO | IN | NUMBER |
| 4 | PN_NUMTRANSVENDA | IN | NUMBER |
| 5 | PN_NUMDIASPROTESTO | IN | NUMBER |
| 6 | PS_PREST | IN | VARCHAR2 |
| 7 | PS_FILIALVIRTUAL | IN | VARCHAR2 |
| 8 | PS_UTILIZAVALORBRUTO | IN | VARCHAR2 |
| 9 | PS_PRIMEIRAIMPRESSAO | IN | VARCHAR2 |
| 10 | PS_SOMACUSTOCARTORIO | IN | NUMBER |
| 11 | PS_GERALOG | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
