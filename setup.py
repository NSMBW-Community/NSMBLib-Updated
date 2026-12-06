import os
import sys

from setuptools import setup, Extension

# 2026-12-06: anything lower than 3.3's limited API version seems to
# cause segfaults for at least some people on macOS
extra_compile_args = ['-DPy_LIMITED_API=0x03030000']

# Workaround for what looks like a weird Python bug?
if os.name != 'nt':
    extra_compile_args.append('-Wno-implicit-function-declaration')

setup(
  name='nsmblib',
  version='2021.10.14.1',
  ext_modules=[
    Extension(
      'nsmblib',
      sources=['nsmblibmodule.c', 'list.c'],
      extra_compile_args=extra_compile_args,
      py_limited_api=True,
    )
  ]
)
