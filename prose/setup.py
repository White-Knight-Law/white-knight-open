from setuptools import setup, find_namespace_packages
setup(
    name="docassemble.ProSeNavigator",
    version="0.1.0",
    description="Plain-language next steps for self-represented litigants. Forked off docassemble-AssemblyLine and ALWeaver.",
    license="MIT",
    url="https://github.com/White-Knight-Law/white-knight-open",
    packages=find_namespace_packages(),
    install_requires=["docassemble.AssemblyLine"],
    zip_safe=False,
    package_data={"": ["data/questions/*.yml", "data/sources/*"]},
)
