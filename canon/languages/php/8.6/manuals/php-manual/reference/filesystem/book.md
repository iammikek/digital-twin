<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

No external libraries are needed to build this extension, but if you want PHP to support LFS (large files) on Linux, then you need to have a recent glibc and you need compile PHP with the following compiler flags: `-D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64`.
