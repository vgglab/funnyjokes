from setuptools import setup, find_packages

setup(
    name="funnyjokes",
    version="1.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        'console_scripts': [
            'telljoke=funnyjokes.cli:main',
        ],
    },
    description="A fun Python package that tells jokes in English and Hindi",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="VGGLab",
    url="https://github.com/vgglab/funnyjokes",
)
