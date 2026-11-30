<!-- Source: PHP Documentation, php/doc-en, language/wrappers/glob.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_wrapper">

glob://

</div>

<div data-wrapper="1" role="stream_wrapper">

Find pathnames matching pattern

</div>

# Description

<div data-wrapper="1" role="stream_wrapper">

The `glob:` stream wrapper.

</div>

# Usage

<div data-wrapper="1" role="stream_wrapper">

- `glob://`

</div>

# Options

| Attribute                                                 | Supported |
|-----------------------------------------------------------|-----------|
| Restricted by [allow_url_fopen](#ini.allow-url-fopen)     | No        |
| Restricted by [allow_url_include](#ini.allow-url-include) | No        |
| Allows Reading                                            | No        |
| Allows Writing                                            | No        |
| Allows Appending                                          | No        |
| Allows Simultaneous Reading and Writing                   | No        |
| Supports `stat`                                           | No        |
| Supports `unlink`                                         | No        |
| Supports `rename`                                         | No        |
| Supports `mkdir`                                          | No        |
| Supports `rmdir`                                          | No        |

Wrapper Summary {role="stream_wrapper"}

# Examples

<div class="example" role="stream_wrapper">

<div class="title">

Basic usage

</div>

```
<?php
// Loop over all *.php files in ext/spl/examples/ directory
// and print the filename and its size
$it = new DirectoryIterator("glob://ext/spl/examples/*.php");
foreach($it as $f) {
    printf("%s: %.1FK\n", $f->getFilename(), $f->getSize()/1024);
}
?>

   
```

    tree.php: 1.0K
    findregex.php: 0.6K
    findfile.php: 0.7K
    dba_dump.php: 0.9K
    nocvsdir.php: 1.1K
    phar_from_dir.php: 1.0K
    ini_groups.php: 0.9K
    directorytree.php: 0.9K
    dba_array.php: 1.1K
    class_tree.php: 1.8K

       

</div>
