"""
Agente simples que usa LangChain + Azure OpenAI para gerar um arquivo de testes pytest
a partir de um arquivo ou trecho Python.

Fluxo:
1. Lê o arquivo-fonte enviado pelo usuário.
2. Monta um prompt pedindo ao modelo para gerar um arquivo de testes Python puro.
3. Salva o resultado em generated_tests/test_<nome>.py

ATENÇÃO: revise o código gerado pelo LLM antes de executar em ambientes sensíveis.
"""
from pathlib import Path
import os
import re

from langchain import LLMChain, PromptTemplate
from langchain.llms import AzureOpenAI

AZURE_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
AZURE_API_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_API_BASE = os.getenv("AZURE_OPENAI_ENDPOINT")

if not (AZURE_DEPLOYMENT and AZURE_API_KEY and AZURE_API_BASE):
    raise EnvironmentError(
        "Variáveis de ambiente AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_KEY e AZURE_OPENAI_ENDPOINT são necessárias"
    )

def load_source(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")
    return p.read_text(encoding="utf-8")

PROMPT_TEMPLATE = """
Você é um gerador de testes automáticos. Receba o conteúdo de um arquivo Python e gere
um arquivo de testes compatível com pytest.

Regras estritas (NÃO quebre isto):
- O arquivo gerado deve ser código Python puro, sem explicações.
- A primeira linha deve ser: `import pytest`.
- Nome do arquivo: `test_<nome_do_arquivo>.py` onde <nome_do_arquivo> é o nome base do arquivo fornecido.
- Deve conter pelo menos uma função `def test_...` para casos de sucesso e pelo menos uma para falha/edge case quando fizer sentido.

Arquivo de entrada:
"""

def build_prompt(source_code: str, filename: str) -> str:
    return PROMPT_TEMPLATE + "\n```python\n" + source_code + "\n```\n\n" + f"Nome do arquivo: {filename}\n"

def infer_test_filename(source_path: str) -> str:
    base = Path(source_path).stem
    base = re.sub(r"[^0-9a-zA-Z_]+", "_", base)
    return f"test_{base}.py"

def create_llm():
    # Inicializa o LLM Azure via LangChain
    llm = AzureOpenAI(deployment_name=AZURE_DEPLOYMENT,
                      openai_api_key=AZURE_API_KEY,
                      openai_api_base=AZURE_API_BASE,
                      temperature=0.0)
    return llm

def generate_tests_from_file(source_path: str, out_dir: str = "generated_tests") -> str:
    source = load_source(source_path)
    filename = Path(source_path).name
    prompt = build_prompt(source, filename)

    llm = create_llm()
    prompt_template = PromptTemplate(input_variables=["text"], template="{text}")
    chain = LLMChain(llm=llm, prompt=prompt_template)

    print("Gerando testes com o modelo... isso pode levar alguns segundos")
    response = chain.run(prompt)

    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    test_filename = infer_test_filename(source_path)
    test_file = out_path / test_filename
    test_file.write_text(response, encoding="utf-8")

    print(f"Arquivo de testes gerado: {test_file}")
    return str(test_file)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Gerar testes pytest a partir de um arquivo Python usando Azure OpenAI + LangChain")
    parser.add_argument("source", help="Caminho para o arquivo Python de entrada")
    parser.add_argument("--out", default="generated_tests", help="Pasta de saída para testes gerados")
    args = parser.parse_args()
    generate_tests_from_file(args.source, args.out)
