#!/usr/bin/env python3
"""
knAIght 2.0 - AI/LLM Pentesting Toolkit
Setup script for package installation
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    with open(requirements_file, encoding="utf-8") as f:
        requirements = [
            line.strip()
            for line in f
            if line.strip() and not line.startswith("#")
        ]

setup(
    name="knaight",
    version="2.0.0-dev",
    author="knAIght Team",
    author_email="",  # TODO: Add email after release
    description="Comprehensive AI/LLM pentesting toolkit with 8 attack vectors",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/knAIght",  # TODO: Update after release
    project_urls={
        "Documentation": "https://github.com/yourusername/knAIght/tree/main/docs",
        "Source": "https://github.com/yourusername/knAIght",
        "Tracker": "https://github.com/yourusername/knAIght/issues",
    },
    packages=find_packages(where=".", exclude=["tests", "tests.*", "examples", "docs"]),
    package_dir={"": "."},
    include_package_data=True,
    python_requires=">=3.10",
    install_requires=requirements,
    extras_require={
        "dev": [
            "black>=23.12.0",
            "flake8>=6.1.0",
            "mypy>=1.7.1",
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "pytest-asyncio>=0.21.1",
            "pytest-mock>=3.12.0",
        ],
        "data": [
            "pandas>=2.1.4",
            "matplotlib>=3.8.2",
        ],
    },
    entry_points={
        "console_scripts": [
            "knaight=src.cli.main:cli",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "Topic :: Software Development :: Testing",
        "License :: OSI Approved :: MIT License",  # TODO: Confirm license
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    keywords="ai llm pentesting security owasp jailbreak prompt-injection",
    license="MIT",  # TODO: Confirm license
    zip_safe=False,
)
