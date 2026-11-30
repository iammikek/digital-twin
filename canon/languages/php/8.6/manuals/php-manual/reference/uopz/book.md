<!-- Source: PHP Documentation, php/doc-en, reference/uopz/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

The uopz - User Operations for Zend - extension exposes Zend Engine functionality normally used at compilation and execution time in order to allow modification of the internal structures that represent PHP code, and for user code to interact with the VM.

uopz supports the following activities:

Overloading some opcodes including ZEND_EXIT and ZEND_NEW

Backup and restore functions and methods

Renaming functions and methods

Copying of functions and methods

Deletion of functions and methods

Redefinition of global and class constants

Deletion of global and class constants

Runtime composition and modification of classes

> [!NOTE]
> All of the activities supported are compatible with opcache

> [!CAUTION]
> PECL uopz 6.1.1 is not compatible with Xdebug \>= 2.9.4. Later uopz versions are not compatible with Xdebug \< 2.9.4.
