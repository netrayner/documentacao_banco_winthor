# 📊 Tabela: PCMOVLOJA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOVLOJA | NUMBER(6,0) | Código sequencial | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo do movimento: Requisição ou Inventário | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTBAIXA | DATE | Data de baixa da movimentação | OPERACIONAL | — |
| CODFUNCAD | NUMBER(8,0) | Código do funcionário do cadastro | OPERACIONAL | — |
| CODFUNEXPEDICAO | NUMBER(8,0) | Código do funcionário de reposição da mercadoria | OPERACIONAL | — |
| CODFUNBAIXA | NUMBER(8,0) | Código do funcionário da baixa | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina de cadastro | OPERACIONAL | — |
| CODMOVLOJAORIG | NUMBER(6,0) | Código da movimentação da loja | OPERACIONAL | — |
| TIPOCANCEL | VARCHAR2(1) | Tipo de cancelamento | OPERACIONAL | — |
| LOCALABASTECIMENTO | VARCHAR2(1) | Local de Abastecimento (gondola ou area de retirada do produto) | OPERACIONAL | — |
| CODLOCALARMAZENAGEM | NUMBER(10,0) | Código do local de armazenagem | OPERACIONAL | — |
| CODIMP | NUMBER(10,0) | Codigo da impressora | OPERACIONAL | — |
| CODFUNCIMP | NUMBER(10,0) | Codigo do Funcionario que imprimiu | OPERACIONAL | — |
| DTPRIMEIRAIMP | DATE | Data da primeira impressão | OPERACIONAL | — |
| DTULTIMAIMP | DATE | Data da ultima impressão | OPERACIONAL | — |
| NUMVIASIMP | NUMBER(10,0) | Numero de vias impressas | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
