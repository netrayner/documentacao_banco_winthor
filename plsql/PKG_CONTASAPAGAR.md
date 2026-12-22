# ⚙️ PACKAGE: PKG_CONTASAPAGAR

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTA](../tables/financeiro/PCCONTA.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCHIST](../tables/fiscal/PCHIST.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Autor      : LUCIANO.LIMA
Criado em  : 09/08/2010
Descrição  : Criação de Package para lançamento de contas a pagar na tabela PCLANC
Tarefa     : 110816
```

### Assinaturas e Parâmetros

#### `INSERIRREGISTRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VCODFILIAL | IN | VARCHAR2 |
| 2 | VCODCONTA | IN | NUMBER |
| 3 | VCPFCNPJ | IN | VARCHAR2 |
| 4 | VHISTORICO | IN | VARCHAR2 |
| 5 | VNUMNOTA | IN | NUMBER |
| 6 | VVALOR | IN | NUMBER |
| 7 | VDTVENC | IN | DATE |
| 8 | VTIPOPARCEIRO | IN | VARCHAR2 |
| 9 | VNOMEFUNC | IN | VARCHAR2 |
| 10 | VRESULTADO | OUT | VARCHAR2 |
| 11 | VMENSAGEM | OUT | VARCHAR2 |

#### `PKG_CONTASAPAGAR`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
