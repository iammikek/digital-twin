<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/php-strip-whitespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

php_strip_whitespace

Return source with stripped comments and whitespace

# Description

    string php_strip_whitespace(string $filename)

Returns the PHP source code in `filename` with PHP comments and whitespace removed. This may be useful for determining the amount of actual code in your scripts compared with the amount of comments. This is similar to using `php -w` from the [commandline](#features.commandline).

# Parameters

`filename`  
Path to the PHP file.

# Return Values

The stripped source code will be returned on success, or an empty string on failure.

> [!NOTE]
> This function respects the value of the [short_open_tag](#ini.short-open-tag) ini directive.

# Examples

<div class="example">

<div class="title">

`php_strip_whitespace` example

</div>

```
<?php
// PHP comment here

/*
 * Another PHP comment
 */

echo        php_strip_whitespace(__FILE__);
// Newlines are considered whitespace, and are removed too:
do_nothing();
?>

    
```

    <?php
     echo php_strip_whitespace(__FILE__); do_nothing(); ?>

        

Notice the PHP comments are gone, as are the whitespace and newline after the first echo statement.

</div>
