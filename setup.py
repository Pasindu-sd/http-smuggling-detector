from setuptools import find_packages, setup


setup(
    name="http-smuggling-detector",
    version="0.1.0",
    description="Assess HTTP request parsing inconsistencies and generate reports.",
    packages=find_packages(include=["core", "core.*", "probes", "probes.*", "output", "output.*"]),
    py_modules=["http_smuggling_detector"],
    install_requires=["requests>=2.31.0", "PyYAML>=6.0.1"],
    entry_points={
        "console_scripts": [
            "http-smuggling-detector=http_smuggling_detector:main",
        ]
    },
)