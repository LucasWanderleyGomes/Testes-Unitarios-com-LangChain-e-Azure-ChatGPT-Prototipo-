
# 🤖 Agente Gerador de Testes com LangChain + Azure OpenAI

Projeto desenvolvido como desafio da DIO.  
O agente em Python recebe um arquivo `.py` e gera automaticamente um arquivo de testes unitários com **pytest**.



## 📂 Estrutura do Projeto

```

dio-agent-tests/
├── agent.py                 # Script principal (gera os testes)
├── examples/                # Exemplos de funções para testar
│   └── math\_ops.py
├── generated\_tests/         # Pasta onde os testes gerados serão salvos
│   └── test\_math\_ops.py     # Exemplo de saída
├── .env.example             # Modelo de variáveis de ambiente
├── requirements.txt         # Dependências do projeto
└── README.md

````

---

## ⚙️ Como configurar o ambiente

1. **Clone este repositório**
   ```bash
   git clone https://github.com/seu-usuario/dio-agent-tests.git
   cd dio-agent-tests


2. **Crie e ative um ambiente virtual (opcional, mas recomendado)**

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. **Instale as dependências**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure suas variáveis de ambiente**

   * Copie `.env.example` para `.env`:

     ```bash
     cp .env.example .env
     ```
   * Preencha as chaves do Azure OpenAI no arquivo `.env`:

     ```
     AZURE_OPENAI_KEY=your_key_here
     AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
     AZURE_OPENAI_DEPLOYMENT_NAME=deployment-name
     ```

---

## 🚀 Como usar

1. Escreva sua função Python (ou use os exemplos em `examples/`).

2. Execute o agente passando o caminho do arquivo:

   ```bash
   python agent.py examples/math_ops.py
   ```

   → Isso vai gerar um arquivo de testes em `generated_tests/test_math_ops.py`.

3. Rode os testes com pytest:

   ```bash
   pytest -v
   ```

---

## 📖 Exemplo prático

Arquivo original (`examples/math_ops.py`):

```python
def soma(a, b):
    return a + b

def divide(a, b):
    return a / b
```

Arquivo gerado (`generated_tests/test_math_ops.py`):

```python
import pytest
from examples.math_ops import soma, divide

def test_soma_casos_basicos():
    assert soma(1, 2) == 3
    assert soma(-1, 1) == 0

def test_divide_casos_basicos():
    assert divide(6, 3) == 2

def test_divide_por_zero_deve_levantar():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
```

---

## ⚠️ Observações Importantes

* Sempre revise o código de teste gerado antes de rodar em ambientes sensíveis.
* O agente foi feito para fins de aprendizado e pode precisar de ajustes em casos mais complexos.
* Dependências: `LangChain`, `OpenAI`, `pytest`, `python-dotenv`.

---

## 🎯 Objetivo

Este projeto demonstra:

* Uso prático de **LangChain + Azure OpenAI**,
* Geração automática de testes unitários,
* Integração com **pytest**,
* Documentação clara no GitHub.



