<!-- Source: PHP Documentation, php/doc-en, appendices/migration84/windows-support.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Windows Support

## Core

Building with Visual Studio now requires at least Visual Studio 2019. However, Visual Studio 2022 is recommended.

AVX(2) CPU support is now properly detected for MSVC builds.

Native AVX-512 builds are now supported via the `--enable-native-intrinsics=avx512` configure option.
