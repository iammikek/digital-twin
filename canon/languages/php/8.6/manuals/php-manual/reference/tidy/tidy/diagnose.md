<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/diagnose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::diagnose

tidy_diagnose

Run configured diagnostics on parsed and repaired markup

# Description

    bool tidy::diagnose()

    bool tidy_diagnose(tidy $tidy)

Runs diagnostic tests on the given tidy `tidy`, adding some more information about the document in the error buffer.

# Parameters

`tidy`  

# Return Values

# Examples

<div class="example">

<div class="title">

`tidy::diagnose` example

</div>

```
<?php

$html = <<< HTML


<p>paragraph</p>
HTML;

$tidy = tidy_parse_string($html);
$tidy->cleanRepair();

// note the difference between the two outputs
echo $tidy->errorBuffer . "\n";

$tidy->diagnose();
echo $tidy->errorBuffer;

?>

    
```

    line 4 column 1 - Warning: <p> isn't allowed in <head> elements
    line 4 column 1 - Warning: inserting missing 'title' element
    line 4 column 1 - Warning: <p> isn't allowed in <head> elements
    line 4 column 1 - Warning: inserting missing 'title' element
    Info: Doctype given is "-//W3C//DTD XHTML 1.0 Strict//EN"
    Info: Document content looks like XHTML 1.0 Strict
    2 warnings, 0 errors were found!

        

</div>

# See Also

tidy::errorBuffer
