from setuptools import setup, find_packages

setup(
    name='mypakage',
    version='0.1.0',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example Python package',
    long_description=open('README.md').read(),
    install_requires=[],
    url='http//github.com/george84408/mypakage',
    author='george nyaga',
    author_email= 'nyagageorgen@gmail.com' 
)