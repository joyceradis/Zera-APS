# Zera APS — prioridades para 2027

Referência de planejamento de produto, revisada documentalmente em **18/12/2026**. Não é protocolo clínico, apuração oficial, homologação ou previsão de receita. A matriz versionada está em [data/planejamento-aps-2027.json](../data/planejamento-aps-2027.json); ela não é carregada pela consulta assistencial e não altera a base de regras do PEC.

## Mudança normativa

A [Portaria GM/MS nº 10.994/2026](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2026/prt10994_14_05_2026.html), art. 1º, nova redação do art. 3º, §§ 3º–7º da Portaria 3.493/2024, encerra a transição parcial dos componentes II (vínculo e acompanhamento territorial) e III (qualidade) a partir do primeiro quadrimestre de 2027, quando a transferência passa a considerar a classificação das equipes. Novas homologações e situações de suspensão seguem regras próprias. A classificação e o repasse não decorrem simplesmente do número de registros lançados.

A [NT nº 8/2026-DEAPS/SAPS/MS](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/notas-tecnicas/2026/nota-tecnica-no-8-2026-deaps-saps-ms.pdf), SEI 0055690090, itens 4.3 e 5.1, quadros 2 e 6, estabelece os pesos abaixo para o componente III de eSF/eAP. Revoga a NT 6/2025. Outros tipos de equipe têm metodologias próprias.

## Matriz de cobertura e prioridade de desenvolvimento

| Indicador | Tema | Peso oficial | Participação nominal | Cobertura na v0.9.1 | Próxima entrega |
|---|---|---:|---:|---|---|
| C2 | Desenvolvimento infantil | 2 | 20% | Não coberto | Primeira lacuna a especificar e validar após P0 |
| C3 | Gestação e puerpério | 2 | 20% | Documental | Revisar e homologar no escopo atual (P0) |
| C7 | Saúde da mulher e prevenção do câncer | 2 | 20% | Documental | Revisar e homologar no escopo atual (P0) |
| C1 | Acesso à APS | 1 | 10% | Não coberto | Especificar após C2; agenda e equilíbrio do acesso |
| C4 | Diabetes | 1 | 10% | Documental | Revisar e homologar no escopo atual (P0) |
| C5 | Hipertensão | 1 | 10% | Documental | Revisar e homologar no escopo atual (P0) |
| C6 | Saúde da pessoa idosa | 1 | 10% | Não coberto | Especificar após C2; cuidado longitudinal |

- A base atual contém 25 regras de C3, C4, C5 e C7 (4 de 7 indicadores, correspondentes a 6 de 10 pontos de **peso nominal**, ou 60%). Não implica 60% de desempenho, pacientes acompanhados ou recursos assegurados; todas as regras ainda dependem dos gates de homologação.
- C2, C3 e C7 somam 60% do peso nominal. C2 é a maior lacuna isolada do escopo (20%); adicioná-lo, após validação, elevaria a cobertura nominal planejada a 80%, não a nota oficial.
- C1 e C6 completariam a cobertura temática nominal, sem diminuir a prioridade assistencial de diabetes, hipertensão, idosos ou acesso. Uma urgência, risco, vulnerabilidade ou necessidade clínica prevalece sobre qualquer indicador.
- Para escolha de ações municipais, além do peso oficial, considerar resultados mensais e quadrimestrais por equipe, população elegível e janelas de acompanhamento, barreiras assistenciais, capacidade e distância aos limites da classificação. Sem esses dados não se ranqueiam problemas de um município nem se estima retorno atribuível à ferramenta.

## Como o peso se relaciona com a classificação

A metodologia quadrimestral usa a média de meses válidos por indicador, com regras específicas para C2 e C3 quando não há encerramentos elegíveis. O conceito é convertido em fator: regular 0,25; suficiente 0,50; bom 0,75; ótimo 1. A soma ponderada gera a nota do componente III (máximo 10 no modelo eSF/eAP).

Em um exemplo estritamente sintético, subir um degrau de conceito em C2, C3 ou C7 acrescenta 0,50 ponto à nota, contra 0,25 nos indicadores de peso 1, mantidos os demais parâmetros. O componente III classifica a nota final assim: regular até 2,5; suficiente acima de 2,5 e abaixo de 5; bom entre 5 e 7,5, inclusive; ótimo acima de 7,5. Não confundir esses limites com os de vínculo e acompanhamento territorial (componente II).

O [Anexo II da Portaria GM/MS nº 7.799/2025](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2025/prt7799_21_08_2025.html) atualiza a tabela XCIX-B. A referência de custeio mensal do componente III para eSF 40h, conforme normas consultadas, é R$ 2.000 (regular), R$ 4.000 (suficiente), R$ 6.000 (bom) e R$ 8.000 (ótimo). A melhora de um indicador só altera essa parcela se houver mudança da classificação final, observadas as regras e condições de pagamento. A título ilustrativo, uma eSF 40h elegível que passa de bom para ótimo no regime integral: diferença de R$ 2.000 por mês no componente III, ou R$ 8.000 em quatro meses. Nenhuma linha clínica tem um preço isolado. Os valores, normas e condições aplicáveis devem ser reconfirmados antes de qualquer projeção.

O Siaps é a fonte oficial dos resultados; monitoramento mensal orienta a intervenção, apuração quadrimestral determina a referência do custeio subsequente e a transmissão deve observar o prazo normativo (NT 8, item 2.7). O Zera APS não apura resultados, não garante repasse e não lê ou escreve no PEC. Análise financeira municipal e de indicadores agregados permanece no escopo do [AuditorES](https://joyceradis.github.io/AuditorES/), não neste produto.

## Sequência de trabalho

1. **P0 existente, antes de novas regras** — preservar e revisar as 25 regras, fontes vigentes, campos, profissionais, exceções e janelas; validar a ergonomia e os caminhos locais em ambiente autorizado, sintético, conforme [#6](https://github.com/joyceradis/Zera-APS/issues/6) e [#7](https://github.com/joyceradis/Zera-APS/issues/7).
2. **P1: C2** — levantar a nota metodológica vigente e o guia de preenchimento, estruturar consultas, acompanhamento, vacinação e visitas conforme suas definições; validar critérios, CBO, modelos, temporalidade, exceções, fontes por regra e cenários sintéticos. Não implementar regras presumidas.
3. **P1: C1 e C6** — definir os critérios oficiais, distinguir ações organizacionais de ações clínicas e validar a pertinência ao modo consulta. C1 exige atenção à agenda/atendimentos programados; C6 exige atenção integral e acompanhamentos. A ordem entre ambos depende de viabilidade e necessidade, não de diferença de peso.
4. **Vigilância normativa** — verificar antes de cada release e no início de cada quadrimestre a Portaria de Consolidação GM/MS nº 6 e alterações, as notas técnicas/metodológicas SAPS e a versão do guia PEC; revisar mudanças, datas de vigência e rastreabilidade antes de alterar a base canônica. Registrar responsável pela revisão clínica e testes. Não automatizar condutas, registros ou importação de dados de pacientes.

Issue de acompanhamento: [#15](https://github.com/joyceradis/Zera-APS/issues/15). A implementação de novos módulos depende das condições do [roadmap](ROADMAP.md).

## Fontes oficiais

- [Portaria 3.493/2024 — metodologia de cofinanciamento](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2024/prt3493_11_04_2024.html).
- [Portaria 7.799/2025 — alterações e Anexo II/XCIX-B](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2025/prt7799_21_08_2025.html).
- [Portaria 10.994/2026 — transição](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2026/prt10994_14_05_2026.html).
- [NT 8/2026 — metodologia e pesos, quadros 2 e 6](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/notas-tecnicas/2026/nota-tecnica-no-8-2026-deaps-saps-ms.pdf).
- [Índice das notas metodológicas C1–C7](https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia).
- [Guia de preenchimento e-SUS APS PEC](https://sisaps.saude.gov.br/sistemas/esusaps/docs/guias-preenchimento%20Atual/equipeaps/). Referência para revisão clínica futura; o documento de planejamento não revisa regras clínicas.
