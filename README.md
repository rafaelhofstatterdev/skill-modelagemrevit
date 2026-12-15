# Modelagem-Revit (skill do Claude)

Uma skill para projetos em Revit via MCP (`send_code_to_revit`). Ela identifica a disciplina e aplica o padrão do escritório (Grupo Empire / Leo Souza Arquitetura):

- **Arquitetônico**: legal e executivo, pranchas, cotas, áreas, pareceres da prefeitura.
- **Hidrossanitário**: esgoto, gordura, pluvial, ETE, caixas, isométricos, memorial de cálculo e parecer sanitário.
- **PPCI / CBMSC**: INs, saídas, sprinklers, hidrantes, GLP, equipamentos IN 21 e memoriais.

Esta skill junta as antigas `arquitetura-modelagem` e `ppci-modelagem` com o padrão hidrossanitário do Silitá e do Fiji (dez/2026).

## Estrutura
- `SKILL.md`: detecção de disciplina, regras, fluxo e resumos.
- `references/comum/`: técnicas Revit/MCP e diagramação de pranchas.
- `references/arquitetura/`, `references/hidrossanitario/`, `references/ppci/`: normas, checklists e estado dos projetos.
- `scripts/`: scripts de PPCI (roteamento, máscaras, isométricos, xlsx).
- `templates/`: memorial hidrossanitário (HTML → Word/PDF).

## Instalar / atualizar
```powershell
powershell -ExecutionPolicy Bypass -File .\instalar.ps1
```
O script copia a skill para `%USERPROFILE%\.claude\skills\modelagem-revit` e gera `dist\modelagem-revit.zip` para enviar em claude.ai (Configurações → Capacidades → Skills).
