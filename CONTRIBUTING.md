# Contributing to JIRA Bug Triage System

Obrigado por considerar contribuir para o JIRA Bug Triage System! Este documento fornece diretrizes e instruções para contribuições.

## 🤝 Código de Conduta

Somos comprometidos com fornecer um ambiente acolhedor e inclusivo para todos os colaboradores. Por favor, leia nosso [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) antes de contribuir.

## 🐛 Reportar Bugs

### Antes de Submeter um Bug

- Verifique se o bug já não foi reportado
- Verifique a documentação
- Teste em um ambiente limpo

### Como Submeter um Bom Bug Report

Inclua:
1. **Resumo claro e descritivo**
2. **Passos específicos para reproduzir**
3. **Comportamento observado vs esperado**
4. **Screenshots/logs** (se aplicável)
5. **Seu ambiente** (OS, Python version, JIRA version)

**Exemplo:**
```
Título: Erro ao calcular Lead Time para tarefas criadas segunda-feira

Passos:
1. Crie uma tarefa segunda-feira
2. Mova para "Done" terça-feira
3. Veja relatório semanal

Esperado: Lead Time correto em horas
Observado: Lead Time em duplicado

Ambiente: Python 3.9, PostgreSQL 13, JIRA Cloud
```

## ✨ Sugerir Enhancements

- Use um título claro e descritivo
- Forneça descrição detalhada
- Listar exemplos concretos
- Explicar por quê será benéfico

## 💻 Pull Requests

### Antes de Começar

1. Fork o repositório
2. Clone seu fork: `git clone https://github.com/seu-user/-jira-bug-triage-system.git`
3. Crie uma branch: `git checkout -b feature/descricao`
4. Configure o ambiente:

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Desenvolvendo

**Estrutura de branches:**
- `feature/` - Novas funcionalidades
- `bugfix/` - Correções de bugs
- `docs/` - Documentação
- `refactor/` - Refatoração de código

**Estilo de código:**
```bash
# Format com black
black src/

# Lint com flake8
flake8 src/

# Checar tipos com mypy
mypy src/

# Organizar imports
isort src/
```

**Commits:**
```
# Use mensagens claras
git commit -m "Add: feature X to improve Y"
git commit -m "Fix: bug in Z that caused problem"
git commit -m "Docs: update README for feature X"

Prefixos:
- Add: Nova funcionalidade
- Fix: Correção de bug
- Docs: Mudanças em documentação
- Refactor: Refatoração
- Test: Adição de testes
- Perf: Melhoria de performance
```

### Testes

Escreva testes para suas mudanças:

```bash
# Execute testes
pytest

# Com cobertura
pytest --cov=src --cov-report=html

# Teste específico
pytest tests/test_metrics.py::test_lead_time_calculation -v
```

**Test Structure:**
```python
# tests/test_metrics.py
import pytest
from src.metrics import calculate_lead_time

def test_lead_time_calculation_single_transition():
    """Test lead time for simple single transition."""
    # Arrange
    task = create_test_task(...)
    transitions = [...]
    
    # Act
    result = calculate_lead_time(task, transitions)
    
    # Assert
    assert result == expected_value
```

### Submeter PR

1. Push para seu fork: `git push origin feature/descricao`
2. Abra um Pull Request
3. Preencha o template de PR
4. Ref para issue relacionada: `Closes #123`

**Template de PR:**
```markdown
## Descrição
Descrição breve do que foi feito.

## Tipo de Mudança
- [ ] Nova funcionalidade
- [ ] Correção de bug
- [ ] Refatoração
- [ ] Documentação

## Testing
- [ ] Testes unitários adicionados
- [ ] Testes integração verificados
- [ ] Cobertura > 80%

## Checklist
- [ ] Seguiu style guide
- [ ] Atualizou documentação
- [ ] Não quebrou testes existentes
- [ ] Testou manualmente

## Issues Relacionadas
Closes #XXX
```

## 📚 Documentação

### Comentários de Código

```python
def calculate_cycle_time(task: Task, transitions: List[Transition]) -> float:
    """
    Calculate cycle time for a task from first in-progress to done.
    
    Cycle time is the time from when work starts (first "In Progress" status)
    to when it's completed ("Done" status).
    
    Args:
        task: Task object with metadata
        transitions: List of state transitions
        
    Returns:
        Cycle time in hours
        
    Raises:
        ValueError: If task has no "In Progress" or "Done" transitions
        
    Example:
        >>> transitions = [...]
        >>> ct = calculate_cycle_time(task, transitions)
        >>> assert ct > 0
    """
    # Implementation
```

### Docstrings (Google Style)

```python
def process_webhook(event: dict) -> dict:
    """Process JIRA webhook event.
    
    Args:
        event: JIRA webhook payload
        
    Returns:
        Processed event with metrics calculated
        
    Raises:
        ValueError: If event format is invalid
        WebhookError: If webhook signature is invalid
    """
```

### README Section

Atualizar README.md para:
- Novas funcionalidades
- Comandos de uso
- Screenshots

## 🔍 Processo de Review

1. **Código Review**: Mínimo 1 aprovação
2. **Testes**: Todos devem passar
3. **Cobertura**: Manter > 80%
4. **Lint**: Sem warnings
5. **Docs**: Documentado adequadamente

**O que procuramos:**
- Código limpo e bem estruturado
- Testes abrangentes
- Documentação clara
- Performance considerada
- Segurança em mente

## 🚀 Release Process

Versioning: `MAJOR.MINOR.PATCH` (Semver)

1. Update `__version__` em `src/__init__.py`
2. Update CHANGELOG.md
3. Create git tag: `git tag v1.2.3`
4. Push tag: `git push origin v1.2.3`
5. GitHub Actions cria release

## ❓ Perguntas?

- **Issues**: Pergunte em GitHub Issues
- **Discussions**: Use GitHub Discussions
- **Slack**: [Link do workspace]
- **Email**: [email de contacto]

## 📖 Recursos Adicionais

- [Python Style Guide (PEP 8)](https://pep8.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [JIRA REST API Docs](https://developer.atlassian.com/cloud/jira/rest/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

## 🎓 Aprender Mais

Novo ao projeto? Comece aqui:
1. Leia [README.md](README.md)
2. Revise [docs/architecture.md](docs/architecture.md)
3. Explore [docs/api-reference.md](docs/api-reference.md) (em breve)
4. Execute testes localmente
5. Inicie com issues tagged `good-first-issue`

---

Obrigado pelas suas contribuições! 🙏
