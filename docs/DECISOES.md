# Registro de decisões técnicas (ADR)

Apenas decisões públicas necessárias para manter este projeto auditável. Hipóteses, experimentos não divulgados e decisões comerciais reservadas não pertencem a este registro. As tarefas ficam nas Issues; as mudanças são rastreadas por PR/commit.

| ID / data | Estado | Decisão e motivo | Alternativa não adotada / limite | Evidência e verificação |
|---|---|---|---|---|
| ADR-001 · 18/12/2026 | Vigente como escopo | Fonte clínica canônica JSON + JS gerado; consulta independente da página inicial | Prontuário próprio, acesso/escrita no PEC, apuração oficial | [Revisão documental](REVISAO-FONTES-2026-11-02.md), [QA](../tests/QA.md); P0 #6/#7 continua aberto |
| ADR-002 · 18/12/2026 | Registrada | Manter Zera APS (operação documental) e AuditorES (gestão agregada) como sistemas separados | Mesclar bases, dados, código, regras ou roadmap | README e [governança](GOVERNANCA.md) |
| ADR-003 · 18/12/2026 | Integrada | Matriz de planejamento APS 2027 fora da UI e da base clínica; pesos oficiais e cobertura temática | Valor por registro, cálculo de repasse, priorização de pacientes por peso | [PR #16](https://github.com/joyceradis/Zera-APS/pull/16), [matriz](PLANEJAMENTO-APS-2027.md), [#15](https://github.com/joyceradis/Zera-APS/issues/15) |
| ADR-004 · 18/12/2026 | Diretriz | P0 antes da expansão; C2 é a primeira lacuna (peso 2), C1/C6 depois | Implementação sem revisão clínica, no piloto ou sem dados de necessidade | [Roadmap](ROADMAP.md), #6, #7, #15 |
| ADR-005 · 18/12/2026 | Diretriz | Publicação mínima e governança de acesso; separar conhecimento proprietário e material público | Alterar visibilidade e licença sem decisão; tornar branches públicas um cofre | [Governança](GOVERNANCA.md), [segurança](../SECURITY.md), [discussão #17](https://github.com/joyceradis/Zera-APS/issues/17) |
| ADR-006 · 18/12/2026 | Diretriz | CI somente leitura e vigilância de fontes sem atualização automática | Elevar permissão do bot, auto-merge, validar clínica com hash ou gastar em serviços | [Governança](GOVERNANCA.md), testes offline, runs e revisão humana |

Para nova decisão: ID/data, contexto, alternativas, decisão, riscos, limites, fonte/evidência e condição de revisão. Em matéria clínica, indicar quem validou e quando, somente com autorização. Não declarar decisões reservadas neste arquivo.
