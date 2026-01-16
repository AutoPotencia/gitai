"""Setup configuration for GitAI."""

from setuptools import setup, find_packages

setup(
    name="gitai",
    version="0.1.0",
    description="Intelligent PR and commit organization tool",
    packages=find_packages(),
    install_requires=[
        "langchain-ollama",
    ],
    entry_points={
        'console_scripts': [
            'gitai=gitai.__main__:main',
        ],
    },
    python_requires=">=3.8",
)
