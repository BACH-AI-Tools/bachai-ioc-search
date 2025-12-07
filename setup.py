#!/usr/bin/env python3
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bach-ioc_search",
    version="1.0.0",
    description="MCP server for accessing Ioc Search API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="bachstudio",
    python_requires=">=3.10",
    install_requires=[
        "fastmcp>=2.0.0",
        "httpx>=0.25.0",
    ],
    py_modules=["server"],
    entry_points={
        "console_scripts": [
            "bach_ioc_search=server:main",
        ],
    },
    package_data={
        "": ["openapi.json"],
    },
    include_package_data=True,
)
