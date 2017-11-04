from distutils.core import setup

setup(name='vocabulary',
      version='0.2.0',
      packages=[
            'vocabulary',
            'vocabulary.commands',
            'vocabulary.groups',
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
