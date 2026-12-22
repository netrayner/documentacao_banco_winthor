# 📊 Tabela: PCVOLUMEOSI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(16,0) | Número da ordem de serviço | OPERACIONAL | — |
| NUMVOL | NUMBER(6,0) | Número do volume de localização do produto | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Matricula do funcionário que realizou a separaração do volume | OPERACIONAL | — |
| CODPROD | NUMBER(16,0) | Código de identificação do produto | OPERACIONAL | — |
| QTSEPARADA | NUMBER(16,0) | Quantidade do produto separada para produto | OPERACIONAL | — |
| NUMLOTE | NUMBER(20,0) | Número do lote informado pelo produto | OPERACIONAL | — |
| CODAUXILIAR | VARCHAR2(20) | Código de barra do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
