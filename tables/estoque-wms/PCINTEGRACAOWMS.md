# 📊 Tabela: PCINTEGRACAOWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(12,0) | Número da O.S. | OPERACIONAL | — |
| COD_ENDERECO | NUMBER(8,0) | Codigo do endereço | OPERACIONAL | — |
| QUANTIDADE_SEPARADA | NUMBER(20,8) | Quantidade Separada | OPERACIONAL | — |
| CODFUNC_OS | NUMBER(8,0) | Código do Funcionario | OPERACIONAL | — |
| TIPO_INTEGRACAO | NUMBER(1,0) | Tipo de Integração | OPERACIONAL | — |
| NUMPALETE | NUMBER(6,0) | Número do palete | OPERACIONAL | — |
| SEQUMA | NUMBER(3,0) | Sequência de movimentação | OPERACIONAL | — |
| CODIGOUMA | NUMBER(14,0) | Código da UMA | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Número de transação no WMS | OPERACIONAL | — |
| NUMAGRUPADOR | NUMBER(10,0) | Número do equipamento agrupador. | OPERACIONAL | — |
| NUMVOLAGRUPADOR | NUMBER(4,0) | Número do volume no agrupador. | OPERACIONAL | — |
| COD_ENDERECO_ORIG | NUMBER(8,0) | Endereço que foi gerado pelo endereçamento do ERP, este campo irá receber a informação de quando for alterado o COD_ENDERECO na execução da OS pelo VOICE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
