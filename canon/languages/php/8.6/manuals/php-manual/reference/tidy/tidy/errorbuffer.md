<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/errorbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::\$errorBuffer

tidy_get_error_buffer

Return warnings and errors which occurred parsing the specified document

# Description

(property):

public

string

null

tidy-\>errorBuffer

:

    string tidy_get_error_buffer(tidy $tidy)

Returns warnings and errors which occurred parsing the specified document.

# Parameters

`tidy`  

# Return Values

Returns the error buffer as a string, or `false` if the buffer is empty.

# Examples

<div class="example">

<div class="title">

`tidy_get_error_buffer` example

</div>

```
<?php
$html = '<p>paragraph</p>';

$tidy = tidy_parse_string($html);

echo tidy_get_error_buffer($tidy);
/* or in OO: */
echo $tidy->errorBuffer;
?>

    
```

    line 1 column 1 - Warning: missing  declaration
    line 1 column 1 - Warning: inserting missing 'title' element

        

</div>

# See Also

tidy_access_count

tidy_error_count

tidy_warning_count
