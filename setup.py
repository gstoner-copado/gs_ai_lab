from setuptools import setup, find_packages

setup(
    name="GS_AI_LAB",
    version="0.1.0",
    description="Agentforce AI Lab Keywords",
    author="Graham Stoner",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=[
        "robotframework",
    ],
)