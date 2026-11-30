<!-- Source: PHP Documentation, php/doc-en, install/pie.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation of PIE and third-party extensions

## Introduction to PIE

[PIE](https://github.com/php/pie) is an installer for PHP, that makes it possible to install third-party PHP extensions, that can then be easily installed and updated. It leverages the PHP extension repository part of [Packagist](https://packagist.org) to find the source code to build the extension, or a Windows binary to download, if it exists. If it downloads the source code, it also knows how to build and install it.

After [installing the requirements and PIE itself](https://github.com/php/pie?tab=readme-ov-file#using-pie---what-do-i-need-to-get-started), you can then install the [MongoDB extension](#mongodb.mongodb) by running the following on the command line.

<div class="example">

<div class="title">

Installing the MongoDB extension with PIE

</div>

```
pie install mongodb/mongodb-extension

   
```

</div>

The ["PIE Usage" documentation](https://php.github.io/pie/#docs/usage) goes into this in more depth.
