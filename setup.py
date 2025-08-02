from setuptools import find_packages, setup

setup(
    name="eargparse",
    version="0.1.0",
    packages=find_packages(),
    author="Burak Sina Akbudak",
    author_email="",
    description="Enhanced argparse experience",
    long_description=open("README.md").read()
    if open("README.md").read()
    else "",
    long_description_content_type="text/markdown",
    # install_requires=[
    # ],
    # Python version requirements
    python_requires=">=3.11",
    # Optional classification metadata
    classifiers=[
        "Programming Language :: Python :: 3.11",
    ],
    entry_points={
        "console_scripts": [
            "eargparse=eargparse.__main__:main",
        ],
    },
)
