<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/tidy-config-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy_config_count

Returns the Number of Tidy configuration errors encountered for specified document

# Description

    int tidy_config_count(tidy $tidy)

Returns the number of errors encountered in the configuration of the specified tidy `tidy`.

# Parameters

`tidy`  

# Return Values

Returns the number of errors.

# Examples

<div class="example">

<div class="title">

`tidy_config_count` example

</div>

```
<?php
$html = '<p>test</I>';

// Invalid values in a configuration array throw a TypeError as of PHP 8.5.0,
// so the invalid value is read from a configuration file
$configFile = tempnam(sys_get_temp_dir(), 'tidy');
file_put_contents($configFile, "wrap: abc\n");

$tidy = tidy_parse_string($html, $configFile);

/* This outputs 1, because 'abc' isn't a valid wrap value */
echo tidy_config_count($tidy);

unlink($configFile);
?>

    
```

    Notice: tidy_parse_string(): There were errors while parsing the Tidy configuration file "/tmp/tidyAbC123" in %s on line %d
    1

        

</div>

# See Also

tidy_get_config

tidy_getopt

tidy_error_count

tidy_warning_count
