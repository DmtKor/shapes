from setuptools import setup, find_packages


def readme():
  with open('README.md', 'r') as f:
    return f.read()


setup(
  name='shapes',
  version='0.0.1',
  author='dmtkor',
  author_email='korablindm@gmail.com',
  description='Library for calculating shapes area.',
  long_description=readme(),
  long_description_content_type='text/markdown',
  url='https://github.com/DmtKor/shapes',
  packages=find_packages(),
  install_requires=[],
  classifiers=[
    'Programming Language :: Python :: 3.11',
    'License :: OSI Approved :: MIT License',
    'Operating System :: OS Independent'
  ],
  keywords='shapes circle triangle area ',
  project_urls={
    'GitHub': 'https://github.com/DmtKor/shapes' 
  },
  python_requires='>=3.13.3'
)