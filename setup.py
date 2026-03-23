from setuptools import setup, find_packages

setup(
    name="canvas-cli",
    version="1.0.0",
    description="CLI tool for downloading and organizing Canvas LMS course content",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=["requests"],
    scripts=["canvas"],
)
