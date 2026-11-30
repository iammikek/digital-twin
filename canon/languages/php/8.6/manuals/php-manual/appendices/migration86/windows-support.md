<!-- Source: PHP Documentation, php/doc-en, appendices/migration86/windows-support.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Windows Support

## Core

The official Windows builds now use Visual Studio 2026 (VS18).

## LibXML

The libxml2 library used by the official Windows builds has been upgraded to version 2.15.3. As a result, DOMDocument::\$documentURI for documents loaded from a local file now contains a native filesystem path instead of a file URI.

## OpenSSL

The OpenSSL library used by the official Windows builds has been upgraded to OpenSSL 4.
