from setuptools import find_packages, setup


setup(
    name="sdd-runtime",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "langgraph>=0.2.0",
        "langchain-core>=0.3.0",
        "langchain-openai>=0.2.0",
        "pydantic>=2.0.0",
        "pyyaml>=6.0.0",
    ],
    entry_points={
        "console_scripts": [
            "sdd=sdd_runtime.cli:main",
        ],
    },
)
