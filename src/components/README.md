"""
Authentication Gateway
=====================

A secure authentication gateway built using Python and Flask.
"""

import os
from setuptools import setup, find_packages

def read_file(filename):
    """Reads the contents of a file."""
    with open(os.path.join(os.path.dirname(__file__), filename)) as f:
        return f.read()

def read_requirements(filename):
    """Reads the requirements from a file."""
    return [line.strip() for line in read_file(filename).splitlines()
            if not line.startswith('#') and not line.startswith('-')]

setup(
    name='auth-gateway',
    version='1.0',
    description='Authentication Gateway',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    url='https://github.com/your-username/auth-gateway',
    author='Your Name',
    author_email='your-email@example.com',
    license='MIT',
    packages=find_packages(exclude=['tests']),
    install_requires=read_requirements('requirements.txt'),
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    keywords=['authentication', 'gateway', 'flask'],
)