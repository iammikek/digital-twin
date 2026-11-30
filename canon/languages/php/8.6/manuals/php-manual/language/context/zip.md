<!-- Source: PHP Documentation, php/doc-en, language/context/zip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_context_option">

Zip context options

</div>

<div data-wrapper="1" role="stream_context_option">

Zip context option listing

</div>

# Description

<div data-wrapper="1" role="stream_context_option">

Zip context options are available for `zip` wrappers.

</div>

# Options

<div data-wrapper="1" role="stream_context_option">

`password`  
Used to specify password used for encrypted archive.

</div>

# Changelog

| Version                | Description       |
|------------------------|-------------------|
| 7.2.0, PECL zip 1.14.0 | Added `password`. |

# Examples

<div id="context.zip.example-password" class="example" role="stream_context_option">

<div class="title">

Basic `password` usage example

</div>

```
<?php
// Read encrypted archive
$opts = array(
    'zip' => array(
        'password' => 'secret',
    ),
);
// create the context...
$context = stream_context_create($opts);

// ...and use it to fetch the data
echo file_get_contents('zip://test.zip#test.txt', false, $context);

?>

    
```

</div>
