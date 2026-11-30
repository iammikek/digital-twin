<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/tidy-error-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy_error_count

Returns the Number of Tidy errors encountered for specified document

# Description

    int tidy_error_count(tidy $tidy)

Returns the number of Tidy errors encountered for the specified document.

# Parameters

`tidy`  

# Return Values

Returns the number of errors.

# Examples

<div class="example">

<div class="title">

`tidy_error_count` example

</div>

```
<?php
$html = '<p>test</i>
<bogustag>bogus</bogustag>';

$tidy = tidy_parse_string($html);

echo tidy_error_count($tidy) . "\n"; //1

echo $tidy->errorBuffer;
?>

    
```

    1
    line 1 column 1 - Warning: missing  declaration
    line 1 column 1 - Warning: inserting implicit <body>
    line 1 column 8 - Warning: discarding unexpected </i>
    line 2 column 1 - Error: <bogustag> is not recognized!
    line 2 column 1 - Warning: discarding unexpected <bogustag>
    line 2 column 16 - Warning: discarding unexpected </bogustag>
    line 1 column 1 - Warning: inserting missing 'title' element

        

</div>

# See Also

tidy_access_count

tidy_warning_count

tidy_config_count
