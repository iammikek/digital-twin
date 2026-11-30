<!-- Source: PHP Documentation, php/doc-en, reference/solr/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

The libxml and curl extensions must also be enabled for the Apache Solr extension to be available.

libxml2 2.6.31 or later is required.

libcurl 7.18.0 or later is also required.

The above library versions are required and attempting to hack the code to make it compile is strongly discouraged. It will fail, possibly with errors that could be hard to debug.

## Installation

<https://pecl.php.net/package/solr>.

For help and support, please visit the extension Google group [Apache Solr PHP Extension](https://groups.google.com/forum/#!forum/php-solr).

> [!NOTE]
> The solr module can be compiled in debug mode by passing the `--enable-solr-debug` flag to configure.
>
> When building manually, be sure to include curl and libxml support within the build.
