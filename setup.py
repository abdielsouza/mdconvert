from setuptools import setup, find_packages

setup(
    name="mdconvert",
    version="0.1.0",
    author="Abdiel Souza",
    author_email="abdielcsouza@gmail.com",
    description="Ferramenta para traduzir e converter arquivos Markdown para outros formatos com limpeza automática de metadados.",
    packages=find_packages(include=["mdconvert", "mdconvert.*"]),
    install_requires=[
        "pypandoc>=1.12",
        "langchain",
        "openai",
        "argparse",
    ],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "mdconvert=mdconvert.cli:app",
        ],
    },
)
