# ⚙️ PROCEDURE: F17_PROCESSARKPI

**Tabelas `PC*` referenciadas:** [PCKPI](../tables/outros/PCKPI.md), [PCKPICONSOLIDADO](../tables/outros/PCKPICONSOLIDADO.md)

### Comentários do Código (Oracle)

```text
mensagens de retorno
K_MSG3 constant varchar2(39)  := 'Consulta incorreta pra este tipo de KPI';
variáveis do processamento do serviço
variáveis para geração do JSON
XSL2    xmltype;
XMLPV   xmltype;
XMLPV2  xmltype;
variáveis de validação
V_XMLVALIDO int;
V_XSD varchar(255);
Validando os dados
recuperando o script do KPI
Esta linha assegura que o bind da variável matrícula não falhará mesmo que a consulta do KPI não faça referência à esta variável
```

### Assinaturas e Parâmetros

#### `F17_PROCESSARKPI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODIGOKPI | IN | NUMBER |
| 2 | P_MATRICULA | IN | NUMBER |
| 3 | CODMSG | OUT | NUMBER |
| 4 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
