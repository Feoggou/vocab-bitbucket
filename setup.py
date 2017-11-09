from distutils.core import setup

setup(name='vocabulary',
      version='0.3.1',
      packages=[
            'vocabulary',
            'vocabulary.commands',
            'vocabulary.entries',
            'vocabulary.reader',
            'vocabulary.search',
            'vocabulary.search.filter',
            'vocabulary.tag',
            'vocabulary.word'
      ],
      package_dir={'': 'src'},
      description='Vocabulary for the CLI',
      author='Samuel Ghinet',
      author_email='fio_244@yahoo.com',
      scripts=['bin/vocabulary']
      )
