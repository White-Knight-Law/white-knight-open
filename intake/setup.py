from setuptools import setup, find_namespace_packages
setup(
    name="docassemble.RemedyIntake",
    version="0.1.0",
    description="Clinician referral and IHELP screening for medical-legal partnerships. Forked off docassemble-AssemblyLine.",
    license="MIT",
    url="https://github.com/White-Knight-Law/white-knight-open",
    packages=find_namespace_packages(),
    install_requires=["docassemble.AssemblyLine"],
    zip_safe=False,
    package_data={"": ["data/questions/*.yml", "data/sources/*"]},
)
