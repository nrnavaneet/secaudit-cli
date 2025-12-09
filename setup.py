from setuptools import setup, find_packages

setup(
    name="secaudit-cli",
    version="1.0.0",
    description="Security Audit and Vulnerability Scanner CLI",
    author="Security Team",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "pyyaml>=6.0",
        "toml>=0.10.2",
        "requests>=2.28.0",
        "colorama>=0.4.6",
        "jinja2>=3.1.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "secaudit=secaudit.cli:main",
        ],
    },
)

