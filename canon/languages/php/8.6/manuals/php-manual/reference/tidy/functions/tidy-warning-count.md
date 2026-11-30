<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/tidy-warning-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy_warning_count

Returns the Number of Tidy warnings encountered for specified document

# Description

    int tidy_warning_count(tidy $tidy)

Returns the number of Tidy warnings encountered for the specified document.

# Parameters

`tidy`  

# Return Values

Returns the number of warnings.

# Examples

<div class="example">

<div class="title">

`tidy_warning_count` example

</div>

```
<?php
$html = '<p>test</i>
<bogustag>bogus</bogustag>';

$tidy = tidy_parse_string($html);

echo tidy_error_count($tidy) . "\n"; //1
echo tidy_warning_count($tidy) . "\n"; //6
?>

    
```

</div>

# See Also

`tidy_error_count`, `tidy_access_count`, `tidy_config_count`
