<!-- Source: PHP Documentation, php/doc-en, reference/zip/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This extension requires [libzip](https://libzip.org/). Version 1.1.2 was bundled in PHP until version 7.3.

Minimal supported version is 0.11, but higher is highly recommended.

Version 1.2 required for encryption support, see ZipArchive::setEncryptionIndex, Version 1.3 required for progress support, see ZipArchive::registerProgressCallback, Version 1.6 required for cancel support, see ZipArchive::registerCancelCallback

## Resource Types

There are two resource types used in the Zip module. The first one is the Zip directory for the Zip archive, the second Zip Entry for the archive entries.
