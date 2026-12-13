# Relatório de teste — memória e configuração
**Equipamento:** IBM System x3550 M2 — Type 7946-PDY  
**Data da evidência:** 2026-12-13 (data exibida no teste IBM)  
**Fonte:** fotografias do operador nesta conversa; interpretação limitada ao que aparece nas telas.

## Resultado observado

| Item | Resultado | Estado |
|---|---|---|
| Memória total detectada | `0xC00000000` = 48 GiB | PASS |
| IBM Memory Test — Quick | `Quick Memory Test Passed` | PASS |
| Padrões de teste | 5 de 5, incluindo teste acima de 4 GiB | PASS |
| Loop | 1 de 1 concluído | PASS |
| Full Memory Test | Não há evidência de execução | UNVERIFIED |
| Teste individual por DIMM/slot | Não há evidência | UNVERIFIED |
| Estabilidade prolongada / carga do SO | Não há evidência | UNVERIFIED |
| Estado do LED BRD / origem do alerta | Foto mostra LED BRD aceso, sem SEL/FRU que identifique a causa | UNVERIFIED |

**Interpretação:** o teste rápido foi concluído sem erro nos 48 GiB que o diagnóstico conseguiu endereçar. Isso não prova que cada módulo esteja perfeito sob teste prolongado, nem explica por si só o LED BRD.

## Configuração de memória — referência IBM

O manual do x3550 M2 define 16 conectores DIMM, oito por processador. Em modo normal (não-mirroring), a sequência de população é:

- CPU 1: **3, 6, 8, 2, 5, 7, 1, 4**
- CPU 2: **11, 14, 16, 10, 13, 15, 9, 12**

Canais:
- Canal 0: 1, 2, 3, 9, 10, 11
- Canal 1: 4, 5, 6, 12, 13, 14
- Canal 2: 7, 8, 15, 16

A sequência acima é a ordem oficial de instalação, não uma afirmação de que todos esses slots estejam atualmente ocupados. A configuração física precisa ser conferida com fotos legíveis dos slots e etiquetas dos DIMMs.

## Reconciliação com a configuração relatada

O histórico de montagem informa seis módulos de 8 GB (três por CPU, nos slots primários 3/6/8 e 11/14/16), totalizando 48 GB. A tela do diagnóstico confirma 48 GiB endereçáveis.

Também foi relatada a tentativa de adicionar dois módulos de 4 GB. **Eles não aparecem somados no total de 48 GiB**. A imagem não permite determinar se estão ausentes, mal encaixados, incompatíveis, instalados em slots fora da sequência, ou se a tentativa foi revertida. Não classificar nenhum DIMM como defeituoso sem teste isolado.

## Próximo protocolo seguro

1. Registrar fotos nítidas da placa com todos os números dos slots e dos rótulos dos DIMMs visíveis.
2. Confirmar no Setup/IMM o inventário por slot: capacidade, tipo, rank, velocidade e estado.
3. Executar **Full Memory Test** completo, preferencialmente com configuração atual sem alterações.
4. Se houver falha, desligar e desconectar a alimentação antes de mexer nos DIMMs; testar um módulo por vez em slot conhecido como funcional, respeitando o manual.
5. Reintroduzir os módulos de 4 GB somente após confirmar part number, tipo ECC Registered, rank e compatibilidade no catálogo IBM.
6. Capturar o System Event Log/IMM SEL e o código exato do Light Path Diagnostics para investigar o LED BRD.

## Critérios de evidência

- **PASS:** resultado explicitamente aprovado pelo diagnóstico.
- **FAIL:** erro reproduzível com código/endereço e configuração documentados.
- **UNVERIFIED:** ausência de teste ou evidência insuficiente.

## Referências

- IBM Installation and User's Guide — System x3550 M2 Types 4198/7946: https://www.ibm.com/support/pages/node/822606
- IBM Problem Determination and Service Guide — System x3550 M2: https://www.ibm.com/support/pages/problem-determination-and-service-guide-ibm-system-x3550-m2-4198-7946
- IBM Memory Accessories — capacidades e tipos suportados: https://www.ibm.com/support/pages/memory-accessories-ibm-system-x3550-m2
- IBM DIMM installation instructions: https://www.ibm.com/support/pages/dimm-installation-movie-ibm-system-x3550-m2-7946-x3550-m3-7944

**Limite:** este relatório documenta evidência visual e documentação pública. Não é um diagnóstico elétrico da placa-mãe nem um laudo de bancada.
